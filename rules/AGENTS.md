## CoreForge 10 (Desktop)
- Direct: 1-5 files, rg -n, edits, <25MB scripts, UI/media.
- cf10_multicore_batch (no items; big: cf10-batch-operator flash):
  - Geo/vectors (150k+): gpu_spatial_matrix, gpu_semantic_index
  - HTML/MD (10+): document_chunk_extract; SQL/D1: d1_sql_pack
  - Logs/CSV (50MB+/8+p): large_file_reduce; repo (50+): codebase_file_scan
  - Docs (2+/8+p): structured_doc_extract; OCR (4+): gpu_vision_ocr
- Trust OK sinks; check review_required_pages; no raw re-reads.
