## CoreForge 10
- Skip 1-5 files, symbol `rg -n`, existing scripts, PDF/media/UI, or `routing_skip_recommended` (use direct).
- `cf10_multicore_batch` (`coreforge-cf10` skill; no `items`; big: `cf10-batch-operator` `flash`):
  - Code/JSONL search (`>=6`, synonyms): `gpu_semantic_index`
  - Regex/AST/secrets (`>=6`, cap `700`): `codebase_file_scan`
  - HTML/MD chunks (`>=10`, cap `450`): `document_chunk_extract`
  - CSV/JSON SQL/D1 (`>=3500`/D1): `d1_sql_pack`, `property_contact_etl`
  - Logs: `partner_compute`; OCR (`>=4` text): `gpu_vision_ocr`; geo (`>=150k`): `gpu_spatial_matrix`
