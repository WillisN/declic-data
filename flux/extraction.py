"""Module 1 : récupérer les données et les garder brutes (couche bronze)."""

import csv
import json
import shutil
import time
from pathlib import Path

import requests

from flux.config import COLONNES_VENTES


class FichierInvalide(Exception):
    """Le fichier reçu n'a pas la structure attendue."""


def verifier_colonnes(chemin: Path) -> None:
    """Lève FichierInvalide si l'en-tête du fichier n'est pas exactement COLONNES_VENTES."""
    # Indice : Lis seulement la première ligne avec csv.reader (séparateur ;).
    # Indice : Compare-la à COLONNES_VENTES. Le message d'erreur doit montrer les colonnes reçues.
    raise NotImplementedError("Exercice 1.1 : à toi de jouer")


def copier_ventes_brutes(jour: str, depot: Path, bronze: Path) -> Path:
    """Vérifie puis copie, sans le modifier, le fichier du jour dans bronze/ventes/jour=AAAA-MM-JJ/ventes.csv."""
    # Indice : Le fichier source s'appelle ventes_AAAA-MM-JJ.csv dans depot.
    # Indice : S'il n'existe pas : FileNotFoundError, avec la date dans le message.
    # Indice : Vérifie les colonnes, crée le dossier cible, copie, renvoie le chemin cible.
    raise NotImplementedError("Exercice 1.2 : à toi de jouer")


def appeler_api(url: str, page: int, essais: int = 4, attente: float = 0.5) -> dict:
    """Appelle une page de l'API. En cas d'erreur 5xx ou de coupure, attend puis réessaie."""
    # Indice : requests.get(url, params={"page": page}, timeout=10)
    # Indice : Statut inférieur à 500 : raise_for_status(), puis renvoie le JSON.
    # Indice : Sinon, ou en cas de ConnectionError ou Timeout : attends, puis réessaie.
    # Indice : Après le dernier essai : RuntimeError, avec le mot indisponible dans le message.
    raise NotImplementedError("Exercice 1.3 : à toi de jouer")


def telecharger_produits(url: str, attente: float = 0.5) -> list[dict]:
    """Parcourt toutes les pages de l'API et renvoie la liste complète des produits."""
    # Indice : Commence à la page 1, ajoute contenu["produits"], arrête-toi quand contenu["derniere_page"] est vrai.
    raise NotImplementedError("Exercice 1.4 : à toi de jouer")


def enregistrer_produits(produits: list[dict], jour: str, bronze: Path) -> Path:
    """Fourni. Écrit le catalogue du jour, un produit par ligne."""
    cible = bronze / "produits" / f"jour={jour}" / "produits.json"
    cible.parent.mkdir(parents=True, exist_ok=True)
    cible.write_text("\n".join(json.dumps(p, ensure_ascii=False) for p in produits), encoding="utf-8")
    return cible
