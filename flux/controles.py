"""Module 2 : les contrôles de qualité. Un contrôle qui échoue arrête le flux."""

from decimal import Decimal

from pyspark.sql import DataFrame
from pyspark.sql import functions as F


class ControleEchoue(Exception):
    """Erreur levée quand les données ne respectent pas une règle."""


def controler_doublons(table: DataFrame, cle: str) -> None:
    """Chaque valeur de la colonne cle doit être unique."""
    # En SQL : SELECT cle FROM table GROUP BY cle HAVING COUNT(*) > 1
    nb_doublons = table.groupBy(cle).count().where("count > 1").count()

    # À TOI (2.7) : Si nb_doublons est supérieur à 0, arrête le flux avec cette ligne :
    #   raise ControleEchoue(f"{nb_doublons} valeur(s) en double dans {cle}")
    raise NotImplementedError("Exercice 2.7 : remplace cette ligne par ton code")


def controler_valeurs_manquantes(table: DataFrame, colonnes: list[str]) -> None:
    """Les colonnes importantes doivent être remplies sur toutes les lignes."""
    for colonne in colonnes:
        nb_vides = table.where(F.col(colonne).isNull()).count()
        # À TOI (2.8) : Sur le modèle de 2.7 : si nb_vides est supérieur à 0, lève ControleEchoue.
        #   Ton message doit contenir le nom de la colonne.
        raise NotImplementedError("Exercice 2.8 : remplace cette ligne par ton code")


def calculer_total(table: DataFrame) -> Decimal:
    """Fourni. Additionne la colonne montant. Renvoie 0 si la table est vide."""
    total = table.agg(F.sum("montant")).first()[0]
    return total or Decimal("0")


def controler_total(acceptees: DataFrame, rejetees: DataFrame, total_caisse: Decimal) -> None:
    """Ventes acceptées + ventes rejetées doit tomber juste avec le total de la caisse."""
    obtenu = calculer_total(acceptees) + calculer_total(rejetees)

    # À TOI (2.9) : Si obtenu est différent de total_caisse, lève ControleEchoue.
    #   Ton message doit montrer les deux montants.
    raise NotImplementedError("Exercice 2.9 : remplace cette ligne par ton code")
