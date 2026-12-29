"""Module 2 : passer de bronze à silver, puis à gold.

Chaque fonction reçoit un DataFrame et en renvoie un autre. Elle ne lit et n'écrit rien :
c'est ce qui permet de la tester, et de l'exécuter aussi bien ici que sur Databricks.
"""

from pyspark.sql import DataFrame, Window
from pyspark.sql import functions as F


def typer_ventes(brut: DataFrame) -> DataFrame:
    """Convertit les textes en vrais types et ajoute la colonne montant.

    horodatage : timestamp, quantite : int, prix_unitaire et montant : decimal(10,2)
    Un code_magasin vide devient NULL.
    """
    # Indice : Le format des dates est dd/MM/yyyy HH:mm:ss.
    # Indice : Les prix ont une virgule : remplace-la avant de convertir.
    raise NotImplementedError("Exercice 2.1 : à toi de jouer")


def dedoublonner(ventes: DataFrame) -> DataFrame:
    """Garde une seule ligne par id_vente, la plus récente."""
    # Indice : Comme en SQL : ROW_NUMBER() OVER (PARTITION BY id_vente ORDER BY horodatage DESC).
    # Indice : Pense à retirer la colonne de rang à la fin.
    raise NotImplementedError("Exercice 2.2 : à toi de jouer")


def reperer_rejets(ventes: DataFrame, produits: DataFrame) -> DataFrame:
    """Ajoute motif_rejet : 'magasin manquant', 'produit inconnu', ou NULL si la ligne est bonne."""
    # Indice : Une jointure à gauche avec les codes produits connus, puis F.when(...).
    # Indice : Le magasin manquant passe avant le produit inconnu.
    raise NotImplementedError("Exercice 2.3 : à toi de jouer")


def enrichir(ventes: DataFrame, produits: DataFrame, magasins: DataFrame) -> DataFrame:
    """Ajoute libelle et categorie (produits), nom_magasin et region (magasins)."""
    # Indice : Deux jointures. Ne prends dans produits que les colonnes utiles.
    raise NotImplementedError("Exercice 2.4 : à toi de jouer")


def ca_par_magasin(ventes: DataFrame) -> DataFrame:
    """Gold : region, nom_magasin, nb_ventes, chiffre_affaires."""
    # Indice : groupBy(...).agg(...)
    raise NotImplementedError("Exercice 2.5 : à toi de jouer")


def ca_par_categorie(ventes: DataFrame) -> DataFrame:
    """Gold : categorie, chiffre_affaires, rang (1 = la catégorie qui rapporte le plus)."""
    # Indice : Calcule d'abord le total, puis le rang avec F.rank() sur une fenêtre.
    raise NotImplementedError("Exercice 2.6 : à toi de jouer")
