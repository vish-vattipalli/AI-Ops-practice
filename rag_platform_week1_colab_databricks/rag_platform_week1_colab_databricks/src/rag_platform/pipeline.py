from pyspark.sql import DataFrame, Window
from pyspark.sql.functions import col, current_timestamp, desc, row_number, to_timestamp, trim


def clean_documents(documents_df: DataFrame) -> DataFrame:
    return documents_df.select(
        trim(col("doc_id")).alias("doc_id"),
        trim(col("title")).alias("title"),
        trim(col("department")).alias("department"),
        trim(col("doc_type")).alias("doc_type"),
        trim(col("classification")).alias("classification"),
        trim(col("source_system")).alias("source_system"),
        trim(col("owner")).alias("owner"),
        to_timestamp(col("created_at")).alias("created_at"),
    ).dropDuplicates(["doc_id"])


def clean_chunks(chunks_df: DataFrame) -> DataFrame:
    return chunks_df.select(
        trim(col("event_id")).alias("event_id"),
        trim(col("doc_id")).alias("doc_id"),
        trim(col("chunk_id")).alias("chunk_id"),
        trim(col("event_type")).alias("event_type"),
        to_timestamp(col("event_ts")).alias("event_ts"),
        trim(col("chunk_text")).alias("chunk_text"),
        col("quality_score").cast("double").alias("quality_score"),
    ).dropna(subset=["doc_id", "chunk_id", "chunk_text"])


def build_curated_chunks(documents_df: DataFrame, chunks_df: DataFrame) -> DataFrame:
    joined_df = chunks_df.join(documents_df, on="doc_id", how="inner")

    ranking_window = Window.partitionBy("doc_id").orderBy(
        desc("event_ts"),
        desc("quality_score")
    )

    return (
        joined_df
        .withColumn("chunk_rank", row_number().over(ranking_window))
        .filter(col("chunk_rank") == 1)
        .withColumn("ingested_at", current_timestamp())
    )
