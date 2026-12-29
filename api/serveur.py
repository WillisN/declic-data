"""Petite API du catalogue produits. Une requête sur trois échoue exprès (erreur 503).

Elle démarre avec ./projet demarrer. Exemple de page : /produits?page=1
"""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from flux.config import REFERENTIEL

PRODUITS = json.loads((REFERENTIEL / "produits_api.json").read_text(encoding="utf-8"))
TAILLE_PAGE = 8


class Catalogue(BaseHTTPRequestHandler):
    appels = 0

    def do_GET(self):
        url = urlparse(self.path)
        if url.path != "/produits":
            return self.repondre(404, {"erreur": "adresse inconnue"})
        Catalogue.appels += 1
        if Catalogue.appels % 3 == 0:
            return self.repondre(503, {"erreur": "service momentanément indisponible"})
        page = int(parse_qs(url.query).get("page", ["1"])[0])
        debut = (page - 1) * TAILLE_PAGE
        self.repondre(
            200,
            {
                "page": page,
                "produits": PRODUITS[debut : debut + TAILLE_PAGE],
                "derniere_page": debut + TAILLE_PAGE >= len(PRODUITS),
            },
        )

    def repondre(self, statut, contenu):
        corps = json.dumps(contenu, ensure_ascii=False).encode("utf-8")
        self.send_response(statut)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corps)))
        self.end_headers()
        self.wfile.write(corps)

    def log_message(self, *args):
        pass


def creer_serveur(port=8000, hote="127.0.0.1"):
    return ThreadingHTTPServer((hote, port), Catalogue)


if __name__ == "__main__":
    creer_serveur(hote=os.environ.get("HOTE_API", "127.0.0.1")).serve_forever()
