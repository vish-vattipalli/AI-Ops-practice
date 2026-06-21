# RAG Platform Week 1 - Data Engineering and Governance

This repo contains a Week 1 implementation for document ingestion and metadata preparation.

The code is designed to run in Google Colab while following Databricks-style patterns:

- raw CSV source files
- Bronze, Silver, Gold data layers
- PySpark joins
- Window ranking
- metadata chunk curation
- Unity Catalog SQL scripts for catalog, schema, table, and RBAC setup

No Databricks workspace is required for the notebook run. Unity Catalog scripts are kept as deployment artifacts under `resources/unity_catalog`.

## Run in Google Colab

1. Upload the zip to Colab.
2. Extract it:

```python
!unzip rag_platform_week1_colab_databricks_style.zip
%cd rag_platform_week1_colab_databricks_style
```

3. Open and run:

```text
notebooks/01_week1_document_ingestion_colab.ipynb
```

The notebook expects data files under:

```text
data/raw/
```

## Databricks alignment

In Databricks, the local path:

```text
data/raw/
```

would be replaced with a Unity Catalog volume path such as:

```text
/Volumes/rag_dev/bronze/raw_docs/
```

The Gold output would be written as a managed Delta table:

```python
curated_df.write.format("delta").mode("overwrite").saveAsTable("rag_dev.gold.curated_document_chunks")
```

For this Colab version, outputs are written as Parquet folders under `data/bronze`, `data/silver`, and `data/gold`.
