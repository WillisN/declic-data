"""Module 2 : passer de bronze (brut) à silver (propre), puis à gold (chiffres pour le métier).

Un DataFrame est une table. Chaque fonction reçoit une table et en renvoie une nouvelle.
"""

from pyspark.sql import DataFrame, Window
from pyspark.sql import functions as F


def typer_ventes(brut: DataFrame) -> DataFrame:
    """Dans un CSV, tout est du texte. Cette fonction donne à chaque colonne son vrai type."""
    # withColumn ajoute une colonne, ou la remplace si elle existe déjà.
    ventes = brut.withColumn("horodatage", F.to_timestamp("horodatage", "dd/MM/yyyy HH:mm:ss"))
    ventes = ventes.withColumn("quantite", F.col("quantite").cast("int"))
    # Un code magasin vide devient NULL.
    ventes = ventes.withColumn("code_magasin", F.when(F.trim("code_magasin") != "", F.trim("code_magasin")))

    # À TOI (2.1) : Deux colonnes à créer, sur le modèle des lignes du dessus :
    #   a. prix_unitaire : F.regexp_replace("prix_unitaire", ",", ".").cast("decimal(10,2)")
    #   b. montant : (F.col("quantite") * F.col("prix_unitaire")).cast("decimal(10,2)")
    raise NotImplementedError("Exercice 2.1 : remplace cette ligne par ton code")
    return ventes


def dedoublonner(ventes: DataFrame) -> DataFrame:
    """Garde une seule ligne par vente, la plus récente."""
    # En SQL : ROW_NUMBER() OVER (PARTITION BY id_vente ORDER BY horodatage DESC)
    fenetre = Window.partitionBy("id_vente").orderBy(F.col("horodatage").desc())
    ventes = ventes.withColumn("rang", F.row_number().over(fenetre))

    # À TOI (2.2) : Le rang 1 est la ligne la plus récente. Renvoie seulement ces lignes :
    #   a. filtre avec .where("rang = 1")
    #   b. retire la colonne devenue inutile avec .drop("rang")
    raise NotImplementedError("Exercice 2.2 : remplace cette ligne par ton code")


def reperer_rejets(ventes: DataFrame, produits: DataFrame) -> DataFrame:
    """Ajoute la colonne motif_rejet. Elle reste à NULL quand la ligne est bonne."""
    # Jointure à gauche : connu vaut True si le produit est au catalogue, NULL sinon.
    catalogue = produits.select("code_produit").distinct().withColumn("connu", F.lit(True))
    ventes = ventes.join(F.broadcast(catalogue), "code_produit", "left")

    # À TOI (2.3) : F.when(condition, valeur) est le CASE WHEN du SQL. On peut en enchaîner deux.
    #   a. si F.col("code_magasin").isNull(), le motif est "magasin manquant"
    #   b. sinon, si F.col("connu").isNull(), le motif est "produit inconnu"
    #   Range le résultat dans une variable nommée motif.
    raise NotImplementedError("Exercice 2.3 : remplace cette ligne par ton code")
    return ventes.withColumn("motif_rejet", motif).drop("connu")


def enrichir(ventes: DataFrame, produits: DataFrame, magasins: DataFrame) -> DataFrame:
    """Ajoute le nom du produit, sa catégorie, le nom du magasin et sa région."""
    # broadcast : la petite table est copiée partout, la grande n'a pas besoin de bouger.
    produits = F.broadcast(produits.select("code_produit", "libelle", "categorie"))
    magasins = F.broadcast(magasins)

    # À TOI (2.4) : Renvoie ventes après deux jointures :
    #   a. .join(produits, "code_produit")
    #   b. .join(magasins, "code_magasin")
    raise NotImplementedError("Exercice 2.4 : remplace cette ligne par ton code")


def ca_par_magasin(ventes: DataFrame) -> DataFrame:
    """Gold : nombre de ventes et chiffre d'affaires de chaque magasin."""
    # En SQL : SELECT ..., COUNT(*), SUM(montant) ... GROUP BY region, nom_magasin
    # À TOI (2.5) : Renvoie ventes.groupBy("region", "nom_magasin").agg(..., ...) avec deux calculs :
    #   a. F.count("*").alias("nb_ventes")
    #   b. F.sum("montant").alias("chiffre_affaires")
    raise NotImplementedError("Exercice 2.5 : remplace cette ligne par ton code")


def ca_par_categorie(ventes: DataFrame) -> DataFrame:
    """Gold : chiffre d'affaires de chaque catégorie, avec son rang (1 = la meilleure)."""
    # À TOI (2.6) : Sur le modèle de 2.5, regroupe par "categorie" et calcule chiffre_affaires.
    #   Range le résultat dans une variable nommée total.
    raise NotImplementedError("Exercice 2.6 : remplace cette ligne par ton code")
    classement = Window.orderBy(F.col("chiffre_affaires").desc())
    return total.withColumn("rang", F.rank().over(classement))
