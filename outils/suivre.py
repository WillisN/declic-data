"""Suit une seule vente à travers tout le flux : ./projet suivre V000093"""

import sys

from flux.config import DEPOT, RACINE
from flux.pipeline import BRONZE, GOLD, SILVER, lire

vente, jour = sys.argv[1], sys.argv[2]


def titre(texte):
    print(f"\n{texte}\n{'-' * len(texte)}")


def existe(couche, table, module):
    if (couche / table / f"jour={jour}").exists():
        return True
    print(f"Pas encore là. Cette étape arrive au module {module}.")
    return False


def court(chemin):
    return chemin.relative_to(RACINE)


# 1. Le fichier envoyé par les caisses.
fichier = DEPOT / f"ventes_{jour}.csv"
if not fichier.exists():
    sys.exit(f"Aucun fichier de ventes pour le {jour}.")
lignes = [(n, x) for n, x in enumerate(fichier.read_text(encoding="utf-8").splitlines(), 1) if x.startswith(vente + ";")]
if not lignes:
    sys.exit(f"La vente {vente} n'est pas dans le fichier du {jour}.")

titre("1. DÉPÔT : ce que les caisses envoient")
print(court(fichier))
for numero, ligne in lignes:
    print(f"  ligne {numero} : {ligne}")
print("Tout est du texte : la date, la quantité, le prix avec une virgule.")
if len(lignes) > 1:
    print("La même vente est arrivée deux fois.")

titre("2. BRONZE : une copie, sans rien changer")
if existe(BRONZE, "ventes", 1):
    print(f"{court(BRONZE / 'ventes' / f'jour={jour}')}/ventes.csv")
    print("Le contenu est identique. Si une règle de calcul est fausse, on peut tout refaire à partir d'ici.")

titre("3. SILVER : la vente nettoyée")
propre = None
if existe(SILVER, "ventes", 2):
    propre = lire(SILVER, "ventes", jour).where(f"id_vente = '{vente}'").first()
    rejetee = lire(SILVER, "ventes_rejetees", jour).where(f"id_vente = '{vente}'").first()
    if rejetee:
        print(court(SILVER / "ventes_rejetees" / f"jour={jour}"))
        print(f"  Vente mise de côté. Motif : {rejetee['motif_rejet']}")
        print("Elle ne compte pas dans le chiffre d'affaires, mais elle n'est pas perdue.")
    if propre:
        print(court(SILVER / "ventes" / f"jour={jour}"))
        for colonne in ("horodatage", "quantite", "prix_unitaire", "montant"):
            print(f"  {colonne:14}{propre[colonne]}   ({type(propre[colonne]).__name__})")
        for colonne in ("libelle", "categorie", "nom_magasin"):
            print(f"  {colonne:14}{propre[colonne]}")
        print("Les types sont corrects, le montant est calculé, le produit et le magasin sont ajoutés.")
        if len(lignes) > 1:
            print("Il ne reste qu'une ligne : le doublon a été retiré.")

titre("4. GOLD : les chiffres que le métier regarde")
if existe(GOLD, "ca_par_magasin", 2):
    if propre:
        magasin = lire(GOLD, "ca_par_magasin", jour).where(f"nom_magasin = '{propre['nom_magasin']}'").first()
        categorie = lire(GOLD, "ca_par_categorie", jour).where(f"categorie = '{propre['categorie']}'").first()
        print(f"  {magasin['nom_magasin']} : {magasin['nb_ventes']} ventes, {magasin['chiffre_affaires']} €")
        print(f"  {categorie['categorie']} : {categorie['chiffre_affaires']} €")
        print(f"Les {propre['montant']} € de cette vente sont dans ces deux totaux.")
    else:
        print("Cette vente n'y est pas : elle a été mise de côté à l'étape 3.")
