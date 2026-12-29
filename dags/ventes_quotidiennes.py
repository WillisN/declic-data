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
    # À TOI (3.2) : en cas d'échec, réessayer 1 fois après 10 secondes. Ajoute cette ligne :
    #   default_args={"retries": 1, "retry_delay": timedelta(seconds=10)},
    tags=["ventes"],
)
def ventes_quotidiennes():
    # ds est fourni par Airflow : c'est la date de la journée traitée, pas la date du jour.
    @task
    def bronze(ds=None):
        from flux.pipeline import etape_bronze

        etape_bronze(ds)

    # À TOI (3.1) : copie les 5 lignes de bronze trois fois, pour silver, controles et gold.
    #   Dans chaque copie, change le nom de la fonction et celui de l'étape (etape_silver, etc.).
    #   Puis remplace la ligne « bronze() » ci-dessous par : bronze() >> silver() >> controles() >> gold()

    bronze()


ventes_quotidiennes()
