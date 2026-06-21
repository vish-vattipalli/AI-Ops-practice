# Week 1 Design Notes

The notebook builds a document ingestion pipeline for RAG preparation.

The mock data represents enterprise documents from systems such as SharePoint, Confluence, Google Drive, and ServiceNow KB.

The pipeline:

1. Reads raw CSV files.
2. Writes Bronze copies.
3. Cleans and standardizes document and chunk data.
4. Joins document metadata with chunk records.
5. Uses window ranking to select the latest and highest-quality chunk per document.
6. Writes Gold curated metadata chunks for downstream embedding work.
7. Keeps Unity Catalog and RBAC as SQL deployment scripts.

The code avoids using Databricks-only APIs so it can run in Colab, but paths and output notes are aligned to Databricks conventions.
