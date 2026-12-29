# Le Déclic Data : projet de départ

Tu vas reconstruire, en Python, Spark et Airflow, un flux de ventes que tu sais sans doute déjà faire avec Talend, SSIS, Informatica, DataStage, du PL/SQL ou un autre outil. Une partie du code est déjà écrite. Cherche les commentaires `À TOI` : ils te disent quoi compléter, étape par étape.

## Démarrer

**Sur ta machine :**

1. Installe [Docker Desktop](https://www.docker.com/products/docker-desktop/) et [VS Code](https://code.visualstudio.com/). Sur Windows, installe aussi [Git](https://git-scm.com/downloads/win).
2. Ouvre Docker Desktop et attends qu'il soit prêt.
3. Dans VS Code, ouvre le dossier du projet (**File**, puis **Open Folder**), puis un terminal (**Terminal**, puis **New Terminal**). Tape :

```bash
./projet demarrer
```

Python, Spark et Airflow sont dans Docker, tu n'as pas à les installer. Compte 5 à 10 minutes la première fois.

**Dans GitHub Codespaces :** tout démarre seul.

À la fin, la commande affiche l'adresse d'Airflow : http://localhost:8080, ou le port libre suivant si celui-ci est déjà pris. Il n'y a pas de mot de passe. Dans Codespaces, passe par l'onglet **Ports**, port 8080.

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
| Suivre une vente, étape par étape | `./projet suivre V000093` |
| Voir le résultat d'une journée | `./projet voir 2026-12-07` |
| Lancer les 8 journées dans Airflow | `./projet activer`, puis `./projet etat` |
| Simuler l'incident | `./projet casser` ou `./projet reparer` |
| Préparer le notebook Databricks | `./projet databricks` |
| Tout arrêter, tout remettre à zéro | `./projet arreter`, `./projet recommencer` |

## Le projet en bref

Une enseigne fictive de 5 magasins dépose chaque soir un fichier de ventes. Une API donne le catalogue des produits. Le flux produit le chiffre d'affaires par magasin et par catégorie.

```mermaid
flowchart LR
  A[Fichier des caisses] --> B["<b>BRONZE</b><br>copie brute"]
  P[API des produits] --> B
  B --> S["<b>SILVER</b><br>données propres"]
  S --> C{Contrôles}
  C --> G["<b>GOLD</b><br>chiffres du métier"]
```

**Pour voir ce qui se passe vraiment,** suis une vente du fichier brut jusqu'au chiffre d'affaires :

```bash
./projet suivre V000093
```

L'explication complète, étape par étape, est dans [COULISSES.md](COULISSES.md) : ce que fait chaque commande, où sont rangées les données, et à quoi ça correspond en entreprise.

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
