"""Prépare un notebook autonome : ton code du module 2 et les données d'une journée, dans un seul fichier."""

import base64
import gzip
from pathlib import Path

from flux.config import DEPOT, RACINE, REFERENTIEL

JOUR = "2026-12-07"
CIBLE = RACINE / "a_importer" / "module2_databricks.py"
MODELE = Path(__file__).with_name("modele_databricks.txt")


def emballer(chemin: Path) -> str:
    return base64.b64encode(gzip.compress(chemin.read_bytes(), mtime=0)).decode()


def main() -> None:
    remplacements = {
        "{{TRANSFORMATION}}": (RACINE / "flux" / "transformation.py").read_text(encoding="utf-8"),
        "{{CONTROLES}}": (RACINE / "flux" / "controles.py").read_text(encoding="utf-8"),
        "{{VENTES}}": emballer(DEPOT / f"ventes_{JOUR}.csv"),
        "{{MAGASINS}}": emballer(REFERENTIEL / "magasins.csv"),
        "{{PRODUITS}}": emballer(REFERENTIEL / "produits_api.json"),
    }
    notebook = MODELE.read_text(encoding="utf-8")
    for repere, contenu in remplacements.items():
        notebook = notebook.replace(repere, contenu)
    CIBLE.parent.mkdir(exist_ok=True)
    CIBLE.write_text(notebook, encoding="utf-8")
    print(f"Notebook prêt : {CIBLE.relative_to(RACINE)}. Télécharge-le, puis importe-le dans Databricks.")


if __name__ == "__main__":
    main()
