# Airflow, Spark et les tests dans une seule image.
FROM ubuntu:24.04

RUN apt-get update \
 && apt-get install -y --no-install-recommends ca-certificates openjdk-21-jre-headless procps python3 python3-venv \
 && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /tmp/
# uv installe les paquets comme pip, en les téléchargeant en parallèle.
RUN python3 -m venv /opt/venv \
 && /opt/venv/bin/pip install --no-cache-dir uv \
 && /opt/venv/bin/uv pip install --no-cache --python /opt/venv/bin/python -r /tmp/requirements.txt \
    -c https://raw.githubusercontent.com/apache/airflow/constraints-3.4.1/constraints-3.12.txt

# Même identifiant que ton utilisateur : les fichiers créés par le flux t'appartiennent.
ARG UID_PROJET=1000
RUN useradd --non-unique --uid ${UID_PROJET} --create-home eleve \
 && install -d -o eleve /airflow

ENV PATH=/opt/venv/bin:$PATH \
    PYTHONPATH=/projet \
    PYTHONDONTWRITEBYTECODE=1
USER eleve
WORKDIR /projet
