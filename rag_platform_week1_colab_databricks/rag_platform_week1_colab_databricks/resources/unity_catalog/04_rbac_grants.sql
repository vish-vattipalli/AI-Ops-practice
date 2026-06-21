-- RBAC grants. Group names are examples and should match workspace identity groups.

GRANT USE CATALOG ON CATALOG rag_dev TO `data_engineers`;
GRANT USE SCHEMA ON SCHEMA rag_dev.bronze TO `data_engineers`;
GRANT USE SCHEMA ON SCHEMA rag_dev.silver TO `data_engineers`;
GRANT USE SCHEMA ON SCHEMA rag_dev.gold TO `data_engineers`;

GRANT SELECT ON TABLE rag_dev.gold.curated_document_chunks TO `data_engineers`;

GRANT USE CATALOG ON CATALOG rag_dev TO `rag_app_users`;
GRANT USE SCHEMA ON SCHEMA rag_dev.gold TO `rag_app_users`;
GRANT SELECT ON TABLE rag_dev.gold.curated_document_chunks TO `rag_app_users`;

GRANT READ VOLUME ON VOLUME rag_dev.silver.embedding_assets TO `data_engineers`;
