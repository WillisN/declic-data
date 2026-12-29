"""Fourni. Enchaîne tes fonctions et écrit les couches bronze, silver et gold.

Tout le flux d'une journée : ./projet jour 2026-12-07
Une seule étape            : ./projet jour 2026-12-07 silver

Relancer une journée remplace ses données, sans jamais les ajouter une deuxième fois.
"""

import csv
import sys
from decimal import Decimal

from pyspark.sql import SparkSession

from flux import controles, extraction, transformation
from flux.config import DEPOT, LAC, REFERENTIEL, URL_API

BRONZE, SILVER, GOLD = LAC / "bronze", LAC / "silver", LAC / "gold"


def ouvrir_spark() -> SparkSession:
    spark = (
        SparkSession.builder.master("local[2]")
        .appName("ventes")
        .config("spark.sql.shuffle.partitions", "4")
        .config("spark.ui.enabled", "false")
        .config("spark.driver.memory", "1g")
        .config("spark.ui.showConsoleProgress", "false")
        .getOrCreate()
    )
    spark.sparkContext.setLogLevel("ERROR")
    return spark


def ecrire(df, couche, table, jour):
    df.write.mode("overwrite").parquet(str(couche / table / f"jour={jour}"))


def lire(couche, table, jour):
    return ouvrir_spark().read.parquet(str(couche / table / f"jour={jour}"))


def etape_bronze(jour):
    extraction.copier_ventes_brutes(jour, DEPOT, BRONZE)
    produits = extraction.telecharger_produits(URL_API)
    extraction.enregistrer_produits(produits, jour, BRONZE)
    print(f"[bronze] {jour} : fichier de ventes et {len(produits)} produits enregistrés")


def etape_silver(jour):
    spark = ouvrir_spark()
    brut = spark.read.csv(str(BRONZE / "ventes" / f"jour={jour}"), sep=";", header=True)
    produits = spark.read.json(str(BRONZE / "produits" / f"jour={jour}"))
    magasins = spark.read.csv(str(REFERENTIEL / "magasins.csv"), sep=";", header=True)
    ventes = transformation.dedoublonner(transformation.typer_ventes(brut))
    ventes = transformation.reperer_rejets(ventes, produits).cache()
    rejets = ventes.where("motif_rejet IS NOT NULL")
    bonnes = transformation.enrichir(ventes.where("motif_rejet IS NULL").drop("motif_rejet"), produits, magasins)
    ecrire(bonnes, SILVER, "ventes", jour)
    ecrire(rejets, SILVER, "ventes_rejetees", jour)
    print(f"[silver] {jour} : {brut.count()} lignes lues, {bonnes.count()} acceptées, {rejets.count()} rejetées")


def etape_controles(jour):
    bonnes, rejets = lire(SILVER, "ventes", jour), lire(SILVER, "ventes_rejetees", jour)
    with open(REFERENTIEL / "totaux_caisse.csv", encoding="utf-8") as f:
        totaux = {x["jour"]: Decimal(x["total_caisse"].replace(",", ".")) for x in csv.DictReader(f, delimiter=";")}
    controles.controler_doublons(bonnes, "id_vente")
    controles.controler_valeurs_manquantes(bonnes, ["horodatage", "code_magasin", "categorie", "montant"])
    controles.controler_total(bonnes, rejets, totaux[jour])
    print(f"[contrôles] {jour} : 3 contrôles réussis")


def etape_gold(jour):
    ventes = lire(SILVER, "ventes", jour)
    ecrire(transformation.ca_par_magasin(ventes), GOLD, "ca_par_magasin", jour)
    ecrire(transformation.ca_par_categorie(ventes), GOLD, "ca_par_categorie", jour)
    lire(GOLD, "ca_par_categorie", jour).orderBy("rang").show()


ETAPES = {"bronze": etape_bronze, "silver": etape_silver, "controles": etape_controles, "gold": etape_gold}

if __name__ == "__main__":
    if len(sys.argv) < 2 or (len(sys.argv) > 2 and sys.argv[2] not in ETAPES):
        sys.exit(__doc__)
    for nom in [sys.argv[2]] if len(sys.argv) > 2 else ETAPES:
        ETAPES[nom](sys.argv[1])
