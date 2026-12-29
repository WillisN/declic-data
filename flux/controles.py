"""Module 2 : les contrôles de qualité. Un contrôle qui échoue arrête le flux."""

from decimal import Decimal

from pyspark.sql import DataFrame
from pyspark.sql import functions as F


class ControleEchoue(Exception):
    """Les données ne respectent pas une règle."""


def controler_doublons(df: DataFrame, cle: str) -> None:
    """Échoue si une valeur de la colonne cle apparaît plusieurs fois."""
    # Indice : Comme en SQL : GROUP BY cle HAVING COUNT(*) > 1.
    raise NotImplementedError("Exercice 2.7 : à toi de jouer")


def controler_valeurs_manquantes(df: DataFrame, colonnes: list[str]) -> None:
    """Échoue si une des colonnes contient au moins un NULL, en nommant les colonnes fautives."""
    # Indice : Compte les NULL de chaque colonne en une seule lecture.
    raise NotImplementedError("Exercice 2.8 : à toi de jouer")


def controler_total(acceptees: DataFrame, rejetees: DataFrame, total_caisse: Decimal) -> None:
    """Échoue si montant accepté + montant rejeté est différent du total annoncé par la caisse."""
    # Indice : Attention : la somme d'une table vide vaut None.
    raise NotImplementedError("Exercice 2.9 : à toi de jouer")
