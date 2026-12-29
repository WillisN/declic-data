import pytest

from flux import extraction
from flux.config import DEPOT, DONNEES


def test_colonnes_correctes():
    extraction.verifier_colonnes(DEPOT / "ventes_2026-12-07.csv")


def test_colonnes_incorrectes():
    with pytest.raises(extraction.FichierInvalide, match="qte"):
        extraction.verifier_colonnes(DONNEES / "pannes" / "ventes_2026-12-14_casse.csv")


def test_copie_identique_et_relancable(tmp_path):
    for _ in range(2):
        cible = extraction.copier_ventes_brutes("2026-12-07", DEPOT, tmp_path)
    assert cible == tmp_path / "ventes" / "jour=2026-12-07" / "ventes.csv"
    assert cible.read_bytes() == (DEPOT / "ventes_2026-12-07.csv").read_bytes()


def test_fichier_absent(tmp_path):
    with pytest.raises(FileNotFoundError, match="2020-01-01"):
        extraction.copier_ventes_brutes("2020-01-01", DEPOT, tmp_path)


def test_api_reessaie_apres_une_erreur(url_api):
    # L'API échoue au 3e appel : la fonction doit réessayer sans planter.
    pages = [extraction.appeler_api(url_api, 1, attente=0)["page"] for _ in range(4)]
    assert pages == [1, 1, 1, 1]


def test_api_abandonne_apres_plusieurs_essais():
    with pytest.raises(RuntimeError, match="indisponible"):
        extraction.appeler_api("http://127.0.0.1:9/produits", 1, essais=2, attente=0)


def test_toutes_les_pages(url_api):
    produits = extraction.telecharger_produits(url_api, attente=0)
    assert len(produits) == 20
    assert len({p["code_produit"] for p in produits}) == 20
