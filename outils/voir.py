"""Affiche les tables gold d'une journée : python -m outils.voir 2026-12-07"""

import sys

from flux.pipeline import GOLD, lire

if __name__ == "__main__":
    for table in ("ca_par_categorie", "ca_par_magasin"):
        print(f"\n{table}, {sys.argv[1]}")
        lire(GOLD, table, sys.argv[1]).orderBy("chiffre_affaires", ascending=False).show(truncate=False)
