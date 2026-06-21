# Databricks-style notebook mirror for Week 1.
# In Databricks, replace local data paths with Unity Catalog volume paths.

from pyspark.sql import SparkSession, Window
from pyspark.sql.functions import col, current_timestamp, desc, row_number, to_timestamp, trim

spark = SparkSession.builder.appName("week1-document-ingestion-governance").getOrCreate()

base_path = "data/raw"
# Databricks example:
# base_path = "/Volumes/rag_dev/bronze/raw_docs"

documents_raw_df = spark.read.option("header", True).csv(f"{base_path}/documents.csv")
chunks_raw_df = spark.read.option("header", True).csv(f"{base_path}/document_chunks.csv")
policy_raw_df = spark.read.option("header", True).csv(f"{base_path}/access_policy.csv")

documents_silver_df = (
    documents_raw_df
    .select(
        trim(col("doc_id")).alias("doc_id"),
        trim(col("title")).alias("title"),
        trim(col("department")).alias("department"),
        trim(col("doc_type")).alias("doc_type"),
        trim(col("classification")).alias("classification"),
        trim(col("source_system")).alias("source_system"),
        trim(col("owner")).alias("owner"),
        to_timestamp(col("created_at")).alias("created_at"),
    )
    .dropDuplicates(["doc_id"])
)

chunks_silver_df = (
    chunks_raw_df
    .select(
        trim(col("event_id")).alias("event_id"),
        trim(col("doc_id")).alias("doc_id"),
        trim(col("chunk_id")).alias("chunk_id"),
        trim(col("event_type")).alias("event_type"),
        to_timestamp(col("event_ts")).alias("event_ts"),
        trim(col("chunk_text")).alias("chunk_text"),
        col("quality_score").cast("double").alias("quality_score"),
    )
    .dropna(subset=["doc_id", "chunk_id", "chunk_text"])
)

joined_chunks_df = (
    chunks_silver_df.alias("c")
    .join(documents_silver_df.alias("d"), on="doc_id", how="inner")
    .select(
        col("doc_id"),
        col("d.title"),
        col("d.department"),
        col("d.doc_type"),
        col("d.classification"),
        col("d.source_system"),
        col("d.owner"),
        col("c.event_id"),
        col("c.chunk_id"),
        col("c.event_type"),
        col("c.event_ts"),
        col("c.chunk_text"),
        col("c.quality_score"),
    )
)

ranking_window = Window.partitionBy("doc_id").orderBy(
    desc("event_ts"),
    desc("quality_score")
)

curated_chunks_df = (
    joined_chunks_df
    .withColumn("chunk_rank", row_number().over(ranking_window))
    .filter(col("chunk_rank") == 1)
    .withColumn("ingested_at", current_timestamp())
)

curated_chunks_df.write.mode("overwrite").parquet("data/gold/curated_document_chunks")

# Databricks target:
# curated_chunks_df.write.format("delta").mode("overwrite").saveAsTable(
#     "rag_dev.gold.curated_document_chunks"
# )
