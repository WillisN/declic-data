# Ce qui se passe en coulisses

Le projet reproduit, en petit, ce qu'une équipe data fait tourner chaque nuit.

## Le chemin des données

```mermaid
flowchart LR
  A[Fichier des caisses] --> B
  P[API des produits] --> B
  B["<b>BRONZE</b><br>copie brute"] --> S["<b>SILVER</b><br>données propres"]
  S --> C{Contrôles}
  C -->|OK| G["<b>GOLD</b><br>chiffres du métier"]
  C -->|écart| X[Le flux s'arrête]
  S -.-> R[Ventes rejetées]
```

Airflow lance ces étapes chaque soir, dans cet ordre.

## Suis une vente

```bash
./projet suivre V000093
```

Cette commande montre ce que devient une vraie ligne du fichier, à chaque étape :

| Étape | Ce que contient la vente | Ce que le code a fait |
|---|---|---|
| Dépôt | `V000093;07/12/2026 12:12:53;M01;P002;2;6,15`, présente deux fois | Rien : c'est ce que les caisses ont envoyé |
| Bronze | La même chose | `copier_ventes_brutes` a gardé une copie |
| Silver | Une seule ligne, `montant` = 12.30, Poêle, Lyon Part-Dieu | `typer_ventes`, `dedoublonner`, `enrichir` |
| Gold | Ses 12,30 € sont dans le total de Lyon et dans celui de Cuisine | `ca_par_magasin`, `ca_par_categorie` |

Essaie aussi `./projet suivre V000207` : cette vente n'a pas de magasin, tu verras où elle est rangée.

## Ce que fait chaque commande

| Commande | En coulisses |
|---|---|
| `./projet demarrer` | Docker lance deux petites machines : l'une avec Python, Spark et Airflow, l'autre qui joue le rôle de l'API |
| `./projet essayer 1` | Python lit le fichier ligne par ligne et compte |
| `./projet essayer 2` | Spark charge le fichier comme une table, prépare un plan, puis calcule |
| `./projet jour DATE` | Les quatre étapes s'enchaînent pour cette journée, comme le ferait Airflow |
| `./projet tester 1` | Chaque fonction est appelée avec des données dont on connaît déjà le bon résultat |
| `./projet activer` | Airflow voit 8 journées à traiter, crée une exécution pour chacune et lance les tâches dans l'ordre |
| `./projet relancer DATE` | Airflow oublie le résultat de cette journée et la recalcule |
| `./projet databricks` | Tes fonctions et une journée de ventes sont réunies dans un seul fichier, prêt à importer |

## Où sont rangées les données

```
lac/
  bronze/ventes/jour=2026-12-07/ventes.csv
  silver/ventes/jour=2026-12-07/part-....parquet
  silver/ventes_rejetees/jour=2026-12-07/part-....parquet
  gold/ca_par_magasin/jour=2026-12-07/part-....parquet
```

- **Un dossier par journée.** On appelle ça une partition. Relancer le 7 décembre remplace ce dossier et ne touche pas aux autres. C'est pour ça qu'on peut relancer sans créer de doublons.
- **Le format Parquet.** Il range les données par colonne et garde leur type. Spark lit seulement les colonnes utiles, ce qui va beaucoup plus vite qu'un CSV sur de gros volumes.

## Le même projet en entreprise

| Ici | En entreprise |
|---|---|
| Le dossier `donnees/depot` | Un serveur de fichiers ou un espace de stockage dans le cloud |
| La fausse API | L'API d'une autre équipe ou d'un fournisseur |
| Le dossier `lac/` | Un data lake : S3, ADLS, ou des tables Databricks |
| Spark sur ta machine | Spark sur un groupe de machines, par exemple avec Databricks |
| Airflow dans Docker | Un Airflow partagé par toute l'équipe |
| `./projet tester` | Les mêmes tests, lancés automatiquement à chaque changement de code |
| Les tables gold | Ce que lisent Power BI, Tableau ou Qlik |

Le code des transformations, lui, change très peu.
