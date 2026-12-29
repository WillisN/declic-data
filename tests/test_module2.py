from datetime import datetime
from decimal import Decimal

import pytest

from flux import controles
from flux import transformation as t
from flux.config import COLONNES_VENTES

D = Decimal


@pytest.fixture
def brut(spark):
    return spark.createDataFrame(
        [
            ("V1", "07/12/2026 09:15:00", "M01", "P1", "2", "10,50"),
            ("V1", "07/12/2026 09:15:00", "M01", "P1", "2", "10,50"),
            ("V2", "07/12/2026 10:00:00", "M01", "P2", "-1", "4,00"),
            ("V3", "07/12/2026 11:00:00", "", "P1", "1", "10,50"),
            ("V4", "07/12/2026 12:00:00", "M02", "P999", "1", "7,00"),
        ],
        COLONNES_VENTES,
    )


@pytest.fixture
def produits(spark):
    return spark.createDataFrame(
        [("P1", "Lampe", "Maison", 10.5), ("P2", "Stylo", "Bureau", 4.0)],
        ["code_produit", "libelle", "categorie", "prix"],
    )


@pytest.fixture
def magasins(spark):
    return spark.createDataFrame(
        [("M01", "Lyon", "ARA"), ("M02", "Paris", "IDF")], ["code_magasin", "nom_magasin", "region"]
    )


def test_typer(brut):
    df = t.typer_ventes(brut)
    types = dict(df.dtypes)
    assert (types["horodatage"], types["quantite"]) == ("timestamp", "int")
    assert types["prix_unitaire"] == types["montant"] == "decimal(10,2)"
    lignes = {x.id_vente: x for x in df.collect()}
    assert lignes["V1"].montant == D("21.00")
    assert lignes["V1"].horodatage == datetime(2026, 12, 7, 9, 15)
    assert lignes["V2"].montant == D("-4.00")
    assert lignes["V3"].code_magasin is None


def test_dedoublonner(brut):
    ids = [x.id_vente for x in t.dedoublonner(t.typer_ventes(brut)).collect()]
    assert sorted(ids) == ["V1", "V2", "V3", "V4"]


def test_dedoublonner_garde_la_plus_recente(spark):
    df = spark.createDataFrame(
        [("V1", datetime(2026, 12, 7, 9), 1), ("V1", datetime(2026, 12, 7, 18), 2)],
        ["id_vente", "horodatage", "quantite"],
    )
    lignes = t.dedoublonner(df).collect()
    assert [x.quantite for x in lignes] == [2]


def test_rejets(brut, produits):
    df = t.reperer_rejets(t.dedoublonner(t.typer_ventes(brut)), produits)
    motifs = {x.id_vente: x.motif_rejet for x in df.collect()}
    assert motifs == {"V1": None, "V2": None, "V3": "magasin manquant", "V4": "produit inconnu"}


def test_enrichir_et_gold(brut, produits, magasins):
    df = t.reperer_rejets(t.dedoublonner(t.typer_ventes(brut)), produits)
    bonnes = t.enrichir(df.where("motif_rejet IS NULL"), produits, magasins)
    assert bonnes.count() == 2
    assert {"libelle", "categorie", "nom_magasin", "region"} <= set(bonnes.columns)
    [ligne] = t.ca_par_magasin(bonnes).collect()
    assert (ligne.nom_magasin, ligne.nb_ventes, ligne.chiffre_affaires) == ("Lyon", 2, D("17.00"))
    rangs = {x.categorie: x.rang for x in t.ca_par_categorie(bonnes).collect()}
    assert rangs == {"Maison": 1, "Bureau": 2}


def test_controle_doublons(brut):
    controles.controler_doublons(brut.dropDuplicates(), "id_vente")
    with pytest.raises(controles.ControleEchoue):
        controles.controler_doublons(brut, "id_vente")


def test_controle_valeurs_manquantes(brut):
    df = t.typer_ventes(brut)
    controles.controler_valeurs_manquantes(df, ["id_vente", "montant"])
    with pytest.raises(controles.ControleEchoue, match="code_magasin"):
        controles.controler_valeurs_manquantes(df, ["id_vente", "code_magasin"])


def test_controle_total(brut):
    df = t.dedoublonner(t.typer_ventes(brut))
    bonnes, rejets, vide = df.where("id_vente < 'V3'"), df.where("id_vente >= 'V3'"), df.where("1 = 0")
    controles.controler_total(bonnes, rejets, D("34.50"))
    controles.controler_total(df, vide, D("34.50"))
    with pytest.raises(controles.ControleEchoue):
        controles.controler_total(bonnes, vide, D("34.50"))
