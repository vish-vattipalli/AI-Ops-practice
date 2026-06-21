-- Gold table that represents curated AI-ready document chunks.

CREATE TABLE IF NOT EXISTS rag_dev.gold.curated_document_chunks (
    doc_id STRING,
    title STRING,
    department STRING,
    doc_type STRING,
    classification STRING,
    source_system STRING,
    owner STRING,
    chunk_id STRING,
    chunk_text STRING,
    event_type STRING,
    event_ts TIMESTAMP,
    quality_score DOUBLE,
    chunk_rank INT,
    ingested_at TIMESTAMP
);
