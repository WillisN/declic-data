"""Première victoire avec Airflow : deux tâches qui se suivent.

Lance ce DAG : ./projet essayer 3
"""

from airflow.sdk import dag, task

PRENOM = "toi"  # À TOI : mets ton prénom, enregistre et relance


@dag(dag_id="bonjour", schedule=None, tags=["decouverte"])
def bonjour():
    @task
    def compter():
        return 430  # ce que renvoie une tâche peut servir à la suivante

    @task
    def annoncer(nombre):
        print(f"Bonjour {PRENOM}, {nombre} ventes sont arrivées.")

    annoncer(compter())


bonjour()
