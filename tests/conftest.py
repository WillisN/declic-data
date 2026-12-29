import logging
import threading

import pytest

logging.getLogger("py4j").setLevel(logging.WARNING)


@pytest.fixture
def url_api():
    from api.serveur import Catalogue, creer_serveur

    Catalogue.appels = 0
    serveur = creer_serveur(0)
    threading.Thread(target=serveur.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{serveur.server_port}/produits"
    serveur.shutdown()


@pytest.fixture(scope="session")
def spark():
    from flux.pipeline import ouvrir_spark

    session = ouvrir_spark()
    yield session
    session.stop()
