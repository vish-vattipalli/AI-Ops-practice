-- Unity Catalog setup script.
-- Execute this in Databricks SQL when a workspace is available.

CREATE CATALOG IF NOT EXISTS rag_dev;

CREATE SCHEMA IF NOT EXISTS rag_dev.bronze;
CREATE SCHEMA IF NOT EXISTS rag_dev.silver;
CREATE SCHEMA IF NOT EXISTS rag_dev.gold;
