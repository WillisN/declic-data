"""Génère les données fictives du projet. Déjà exécuté : tu n'as pas besoin de le relancer."""

import csv
import json
import random
from datetime import date, datetime, timedelta
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1] / "donnees"
MAGASINS = [
    ("M01", "Lyon Part-Dieu", "Auvergne-Rhône-Alpes"),
    ("M02", "Paris Bastille", "Île-de-France"),
    ("M03", "Lille Centre", "Hauts-de-France"),
    ("M04", "Marseille Prado", "Provence-Alpes-Côte d'Azur"),
    ("M05", "Nantes Commerce", "Pays de la Loire"),
]
CATEGORIES = {
    "Cuisine": ["Casserole", "Poêle", "Bouilloire", "Planche à découper", "Couteau"],
    "Maison": ["Lampe", "Coussin", "Plaid", "Miroir", "Vase"],
    "Bureau": ["Carnet", "Stylo", "Organiseur", "Support écran", "Tapis de souris"],
    "Jardin": ["Arrosoir", "Sécateur", "Pot", "Gants", "Lanterne"],
}
COLONNES = ["id_vente", "horodatage", "code_magasin", "code_produit", "quantite", "prix_unitaire"]


def fr(x):
    return f"{x:.2f}".replace(".", ",")


def main():
    r = random.Random(42)
    produits, n = [], 1
    for cat, noms in CATEGORIES.items():
        for nom in noms:
            produits.append(
                {"code_produit": f"P{n:03d}", "libelle": nom, "categorie": cat, "prix": round(r.uniform(4, 90), 2)}
            )
            n += 1
    (RACINE / "referentiel" / "produits_api.json").write_text(
        json.dumps(produits, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    with open(RACINE / "referentiel" / "magasins.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["code_magasin", "nom_magasin", "region"])
        w.writerows(MAGASINS)
    totaux, compteur = [], 1
    for i in range(8):
        jour = date(2026, 12, 7) + timedelta(days=i)
        lignes, total = [], 0
        for _ in range(r.randint(380, 520)):
            p = r.choice(produits)
            q = r.choices([1, 2, 3, 4, -1], [60, 22, 9, 5, 4])[0]
            h = datetime(jour.year, jour.month, jour.day, r.randint(9, 19), r.randint(0, 59), r.randint(0, 59))
            magasin, code = r.choice(MAGASINS)[0], p["code_produit"]
            tirage = r.random()
            if tirage < 0.012:
                magasin = ""
            elif tirage < 0.022:
                code = "P999"
            lignes.append([f"V{compteur:06d}", h.strftime("%d/%m/%Y %H:%M:%S"), magasin, code, q, fr(p["prix"])])
            total += round(q * p["prix"] * 100)
            compteur += 1
        lignes += [list(x) for x in r.sample(lignes, r.randint(6, 12))]
        r.shuffle(lignes)
        totaux.append([jour.isoformat(), fr(total / 100)])
        dossier = RACINE / ("depot" if i < 7 else "pannes")
        with open(dossier / f"ventes_{jour}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(COLONNES)
            w.writerows(lignes)
        if i == 7:
            texte = (dossier / f"ventes_{jour}.csv").read_text(encoding="utf-8")
            (dossier / f"ventes_{jour}_casse.csv").write_text(texte.replace(";quantite;", ";qte;", 1), encoding="utf-8")
    with open(RACINE / "referentiel" / "totaux_caisse.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["jour", "total_caisse"])
        w.writerows(totaux)


if __name__ == "__main__":
    main()
