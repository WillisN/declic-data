"""Première victoire en Python : compter les ventes d'un magasin.

Lance ce fichier : ./projet essayer 1
"""

import csv

FICHIER = "donnees/depot/ventes_2026-12-07.csv"
MAGASIN = "M01"  # À TOI : remplace M01 par M04, enregistre et relance

# 1. Ouvrir le fichier et ranger chaque ligne dans une liste.
with open(FICHIER, encoding="utf-8") as fichier:
    ventes = list(csv.DictReader(fichier, delimiter=";"))

# 2. Parcourir les ventes une par une, et compter celles du magasin.
compteur = 0
for vente in ventes:
    if vente["code_magasin"] == MAGASIN:
        compteur = compteur + 1

# 3. Afficher le résultat.
print(f"Le fichier contient {len(ventes)} lignes.")
print(f"Le magasin {MAGASIN} en a {compteur}.")
