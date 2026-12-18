## CoreForge 10
- Skip 1-5 files, rg -n, existing scripts, audio/video/UI, or routing_skip_recommended.
- cf10_multicore_batch (coreforge-cf10 skill; no items; big: cf10-batch-operator flash):
  - PDF/DOCX/XLSX (2+/8+p): structured_doc_extract
  - Logs (5MB+): large_file_reduce; SLA: partner_compute
  - HTML/MD (10+): document_chunk_extract; OCR (4+): gpu_vision_ocr
  - Search (6+, synonyms): gpu_semantic_index; regex/AST/secrets (6+): codebase_file_scan
  - SQL/D1: d1_sql_pack, property_contact_etl; geo (150k+): gpu_spatial_matrix
- Trust OK sink/text outputs; skip re-reading raw images/PDFs.
