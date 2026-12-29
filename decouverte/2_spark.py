"""Première victoire avec Spark : ta requête SQL marche déjà.

Lance ce fichier : ./projet essayer 2
"""

from pyspark.sql import functions as F

from flux.pipeline import ouvrir_spark

COLONNE = "code_magasin"  # À TOI : remplace code_magasin par code_produit, enregistre et relance

spark = ouvrir_spark()
ventes = spark.read.csv("donnees/depot/ventes_2026-12-07.csv", sep=";", header=True)

# 1. En SQL, comme tu le fais déjà.
ventes.createOrReplaceTempView("ventes")
print("En SQL :")
spark.sql(f"SELECT {COLONNE}, COUNT(*) AS nb FROM ventes GROUP BY {COLONNE} ORDER BY nb DESC LIMIT 5").show()

# 2. La même chose en PySpark. Compare les deux résultats.
print("En PySpark :")
ventes.groupBy(COLONNE).agg(F.count("*").alias("nb")).orderBy(F.desc("nb")).limit(5).show()
