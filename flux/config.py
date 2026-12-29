"""Chemins et réglages du projet. Rien à modifier ici."""

import os
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
DONNEES = RACINE / "donnees"
DEPOT = DONNEES / "depot"  # fichiers déposés chaque jour par la caisse
REFERENTIEL = DONNEES / "referentiel"
LAC = Path(os.environ.get("LAC", RACINE / "lac"))  # bronze, silver et gold
URL_API = os.environ.get("URL_API", "http://localhost:8000/produits")

COLONNES_VENTES = ["id_vente", "horodatage", "code_magasin", "code_produit", "quantite", "prix_unitaire"]
