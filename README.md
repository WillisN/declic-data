# Le Déclic Data : projet de départ

Tu vas reconstruire, en Python, Spark et Airflow, un flux de ventes que tu sais sans doute déjà faire avec Talend, SSIS, Informatica, DataStage, du PL/SQL ou un autre outil. Une partie du code est déjà écrite. Cherche les commentaires `À TOI` : ils te disent quoi compléter, étape par étape.

## Le contexte : à quoi sert ce projet

Tu travailles pour une enseigne fictive de 5 magasins : Lyon, Paris, Lille, Marseille et Nantes. Elle vend des articles de cuisine, de maison, de bureau et de jardin, environ 450 ventes par jour.

Chaque matin à 8 h, trois personnes attendent le même chiffre, le chiffre d'affaires de la veille :

| Qui | Sa question | Ce qu'elle décide avec |
|---|---|---|
| La directrice commerciale | Quel magasin décroche ? | Où lancer une promotion |
| Le responsable de magasin | Qu'est-ce qui se vend ? | Quoi remettre en rayon |
| Le contrôle de gestion | Ce total est-il juste ? | S'il peut le publier |

**Le problème :** le fichier envoyé par les caisses est imparfait. Le 7 décembre, si on l'additionne tel quel, on trouve 21 690,99 €. Les caisses ont encaissé 21 396,28 €. Dix ventes sont arrivées deux fois, soit 294,71 € de trop. Sur la semaine, l'écart monte à 2 284,82 €. Et 8 ventes du jour sont incomplètes : sans magasin, par exemple.

**Ta mission :** livrer chaque matin un chiffre d'affaires juste, par magasin et par catégorie, et pouvoir l'expliquer.

## Démarrer

**Sur ta machine :**

1. Installe [Docker Desktop](https://www.docker.com/products/docker-desktop/) et [VS Code](https://code.visualstudio.com/). Sur Windows, installe aussi [Git](https://git-scm.com/downloads/win).
2. Ouvre Docker Desktop et attends qu'il soit prêt.
3. Dans VS Code, ouvre le dossier du projet (**File**, puis **Open Folder**), puis un terminal (**Terminal**, puis **New Terminal**). Tape :

```bash
./projet demarrer
```

Python, Spark et Airflow sont dans Docker, tu n'as pas à les installer. Compte 5 à 10 minutes la première fois.

À la fin, la commande affiche l'adresse d'Airflow : http://localhost:8080, ou le port libre suivant si celui-ci est déjà pris. Il n'y a pas de mot de passe.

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

## Le flux en bref

Chaque soir, le flux lit le fichier des ventes et une API qui donne le catalogue des produits. Il nettoie, contrôle, puis calcule le chiffre d'affaires.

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
| `lac/` | Créé par le flux : bronze, silver, gold |

Toutes les données sont inventées. N'ajoute jamais ici de données d'un client ou d'un employeur.
