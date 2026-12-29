"""Module 3 : le flux de ventes, exécuté chaque jour par Airflow."""

from datetime import datetime, timedelta

from airflow.sdk import dag, task


@dag(
    dag_id="ventes_quotidiennes",
    schedule="0 20 * * *",  # chaque soir à 20 h UTC, quand les magasins ont envoyé leurs ventes
    start_date=datetime(2026, 12, 7),
    end_date=datetime(2026, 12, 15),
    catchup=True,  # rattrape les journées passées
    max_active_runs=1,  # une journée à la fois
    # Exercice 3.2 : une tâche en échec doit réessayer 1 fois, après 10 secondes (default_args)
    tags=["ventes"],
)
def ventes_quotidiennes():
    # ds est fourni par Airflow : c'est la date de la journée traitée, pas la date du jour.
    @task
    def bronze(ds=None):
        from flux.pipeline import etape_bronze

        etape_bronze(ds)

    # Exercice 3.1 : ajoute les tâches silver, controles et gold sur le même modèle,
    # puis enchaîne les quatre avec l'opérateur >>

    bronze()


ventes_quotidiennes()
