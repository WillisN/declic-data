# Le Déclic Data : projet de départ

Tu vas reconstruire, en Python, Spark et Airflow, un flux de ventes que tu sais sans doute déjà faire avec Talend, SSIS, Informatica, DataStage, du PL/SQL ou un autre outil. Une partie du code est déjà écrite. Cherche les commentaires `À TOI` : ils te disent quoi compléter, étape par étape.

## Démarrer

**Sur ta machine :** installe [Docker Desktop](https://www.docker.com/products/docker-desktop/), ouvre-le, puis lance cette commande dans le dossier du projet.

```bash
./projet demarrer
```

Rien d'autre à installer : Python, Spark et Airflow sont dans Docker. Compte 5 à 10 minutes la première fois. Sur Windows, tape les commandes dans **Git Bash**, installé avec Git.

**Dans GitHub Codespaces :** tout démarre seul.

Airflow est ensuite sur http://localhost:8080, sans mot de passe (dans Codespaces : onglet **Ports**, port 8080). Si ce port est déjà pris : `PORT=8081 ./projet demarrer`.

## Ta première victoire

```bash
./projet essayer 1      # Python : compter les ventes d'un magasin
./projet essayer 2      # Spark : une requête SQL, puis la même en PySpark
./projet essayer 3      # Airflow : un DAG de deux tâches
```

Chaque exemple tient en 25 lignes environ. Ouvre le fichier, change la ligne marquée `À TOI` et relance.

## Les commandes utiles

| Je veux | Commande |
|---|---|
| Voir toutes les commandes | `./projet` |
| Lancer un petit exemple | `./projet essayer 1` (puis 2 et 3) |
| Vérifier mes exercices | `./projet tester 1` (puis 2 et 3) |
| Traiter une journée complète | `./projet jour 2026-12-07` |
| Lancer une seule étape | `./projet jour 2026-12-07 silver` |
| Voir le résultat d'une journée | `./projet voir 2026-12-07` |
| Lancer les 8 journées dans Airflow | `./projet activer`, puis `./projet etat` |
| Simuler l'incident | `./projet casser` ou `./projet reparer` |
| Préparer le notebook Databricks | `./projet databricks` |
| Tout arrêter, tout remettre à zéro | `./projet arreter`, `./projet recommencer` |

## Le projet en bref

Une enseigne fictive de 5 magasins dépose chaque soir un fichier de ventes. Une API donne le catalogue des produits. Le flux produit le chiffre d'affaires par magasin et par catégorie.

```
fichier + API  >  bronze (brut)  >  silver (propre)  >  contrôles  >  gold (métier)
```

| Dossier | Contenu |
|---|---|
| `flux/` | Le code du flux |
| `decouverte/` | Les petits exemples pour commencer |
| `dags/` | Les DAG Airflow |
| `tests/` | Les tests qui valident chaque module |
| `api/`, `outils/` | Fournis : le catalogue produits et les outils du projet |
| `donnees/` | Les données fictives et l'incident du module 3 |
| `positionnement/` | Tes annonces et ta page de positionnement |
| `lac/` | Créé par le flux : bronze, silver, gold |

Toutes les données sont inventées. N'ajoute jamais ici de données d'un client ou d'un employeur.
