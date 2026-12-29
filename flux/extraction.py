"""Module 1 : récupérer les données et les garder telles quelles (couche bronze)."""

import csv
import json
import shutil
import time
from pathlib import Path

import requests

from flux.config import COLONNES_VENTES


class FichierInvalide(Exception):
    """Erreur levée quand le fichier reçu n'a pas les bonnes colonnes."""


def verifier_colonnes(chemin: Path) -> None:
    """Arrête le flux si les colonnes du fichier ne sont pas celles qu'on attend."""
    # Étape 1 : lire seulement la première ligne, celle qui contient les noms des colonnes.
    with open(chemin, encoding="utf-8", newline="") as fichier:
        entete = next(csv.reader(fichier, delimiter=";"), [])

    # Étape 2 : comparer avec la liste attendue.
    # À TOI (1.1) : Si entete est différent de COLONNES_VENTES, arrête le flux avec cette ligne :
    #   raise FichierInvalide(f"Colonnes attendues : {COLONNES_VENTES}, reçues : {entete}")
    raise NotImplementedError("Exercice 1.1 : remplace cette ligne par ton code")


def copier_ventes_brutes(jour: str, depot: Path, bronze: Path) -> Path:
    """Copie le fichier du jour dans bronze, sans le modifier. Renvoie le chemin de la copie."""
    source = depot / f"ventes_{jour}.csv"
    cible = bronze / "ventes" / f"jour={jour}" / "ventes.csv"

    # Étape 1 : si le fichier n'est pas arrivé, le dire clairement.
    if not source.exists():
        raise FileNotFoundError(f"Aucun fichier de ventes pour le {jour} dans {depot}")

    # Étape 2 : vérifier, puis copier.
    # À TOI (1.2) : Trois lignes, dans cet ordre :
    #   a. vérifie les colonnes de source, avec ta fonction verifier_colonnes
    #   b. crée le dossier : cible.parent.mkdir(parents=True, exist_ok=True)
    #   c. copie le fichier : shutil.copy(source, cible)
    raise NotImplementedError("Exercice 1.2 : remplace cette ligne par ton code")
    return cible


def appeler_api(url: str, page: int, essais: int = 4, attente: float = 0.5) -> dict:
    """Demande une page à l'API. Si elle est en panne, attend un peu puis réessaie."""
    for essai in range(1, essais + 1):
        # Étape 1 : poser la question. Si personne ne répond, reponse vaut None.
        try:
            reponse = requests.get(url, params={"page": page}, timeout=10)
        except (requests.ConnectionError, requests.Timeout):
            reponse = None

        # Étape 2 : si la réponse est utilisable, on la renvoie et c'est terminé.
        # À TOI (1.3) : Si reponse n'est pas None et que reponse.status_code est inférieur à 500 :
        #   a. reponse.raise_for_status() arrête tout si c'est notre demande qui est fausse (4xx)
        #   b. renvoie le contenu avec return reponse.json()
        raise NotImplementedError("Exercice 1.3 : remplace cette ligne par ton code")

        # Étape 3 : sinon, attendre un peu plus longtemps à chaque essai.
        time.sleep(attente * essai)

    raise RuntimeError(f"API indisponible après {essais} essais")


def telecharger_produits(url: str, attente: float = 0.5) -> list[dict]:
    """L'API donne 8 produits par page. Cette fonction lit toutes les pages."""
    produits = []
    page = 1
    while True:
        contenu = appeler_api(url, page, attente=attente)
        # À TOI (1.4) : contenu["produits"] est une liste, contenu["derniere_page"] vaut True ou False.
        #   a. ajoute les produits reçus : produits.extend(contenu["produits"])
        #   b. si c'est la dernière page, termine avec return produits
        #   c. sinon, passe à la page suivante : page = page + 1
        raise NotImplementedError("Exercice 1.4 : remplace cette ligne par ton code")


def enregistrer_produits(produits: list[dict], jour: str, bronze: Path) -> Path:
    """Fourni. Écrit le catalogue du jour, un produit par ligne."""
    cible = bronze / "produits" / f"jour={jour}" / "produits.json"
    cible.parent.mkdir(parents=True, exist_ok=True)
    lignes = [json.dumps(produit, ensure_ascii=False) for produit in produits]
    cible.write_text("\n".join(lignes), encoding="utf-8")
    return cible
