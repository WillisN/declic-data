"""Vérifie la structure du DAG, sans lancer Airflow."""

import importlib.util

import pytest

from flux.config import RACINE


@pytest.fixture(scope="module")
def dag():
    pytest.importorskip("airflow")
    spec = importlib.util.spec_from_file_location("dag_ventes", RACINE / "dags" / "ventes_quotidiennes.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.ventes_quotidiennes()


def test_les_quatre_taches(dag):
    assert set(dag.task_ids) == {"bronze", "silver", "controles", "gold"}


def test_ordre(dag):
    suivantes = {i: dag.get_task(i).downstream_task_ids for i in dag.task_ids}
    assert suivantes == {"bronze": {"silver"}, "silver": {"controles"}, "controles": {"gold"}, "gold": set()}


def test_reprise_et_rattrapage(dag):
    assert dag.catchup is True
    assert dag.max_active_runs == 1
    assert all(dag.get_task(i).retries >= 1 for i in dag.task_ids)
