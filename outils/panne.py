"""Simule un incident sur le fichier du 14 décembre (module 3).

./projet casser    dépose un fichier dont une colonne a été renommée
./projet reparer   dépose le fichier corrigé, comme si la source l'avait renvoyé
"""

import shutil
import sys

from flux.config import DEPOT, DONNEES

JOUR = "2026-12-14"
FICHIERS = {"casser": f"ventes_{JOUR}_casse.csv", "reparer": f"ventes_{JOUR}.csv"}

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in FICHIERS:
        sys.exit(__doc__)
    shutil.copy(DONNEES / "pannes" / FICHIERS[sys.argv[1]], DEPOT / f"ventes_{JOUR}.csv")
    print(f"Fichier du {JOUR} déposé, {'colonne renommée' if sys.argv[1] == 'casser' else 'version corrigée'}.")
