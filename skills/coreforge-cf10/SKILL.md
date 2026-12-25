---
name: coreforge-cf10
description: Desktop multi-core CPU SIMD + GPU compute cookbook for Google Gemini (Antigravity & Gemini CLI) on CoreForge 10 v3.2+: GPU/3D-indexed spatial & vector joins, saved HTML->SQLite/JSONL contact & RAG ETL, O(1) giant/partitioned NDJSON/CSV log reduction with exact sums, CSV/JSON->SQLite & <100KB D1 UPSERT SQL, multi-rule repo occurrence/AST/secret scans, and supporting PDF/DOCX/XLSX/OCR folder extraction.
---

# CoreForge 10 — Desktop Compute Cookbook for Google Gemini (`v0.6.0-rc.1`)

CoreForge 10 offloads heavy local desktop compute to your workstation's compiled multi-core CPU SIMD (`NEON` / `AVX2`) and GPU (`Apple Metal` / `NVIDIA CUDA` / `Vulkan`) engine via the compact 2-tool `cf10-agent` MCP surface (`cf10_multicore_status`, `cf10_multicore_batch`).

> *Cross-Platform Isolation:* Running multiple AI assistants on one computer? Use only the sovereign plugin for each assistant (`https://github.com/HalMaor/coreforge10-plugins`). Desktop CoreForge 10 is completely separate from the mobile iOS/Android scanner app (`CoreForge 10 Light`).

## 1. When Native Gemini Tools Win (Stay Direct — Zero CF-10 Overhead)
- **`1–5` known files, `git diff`/`git log`, or code edits:** Use native `read_file`, `edit_file`, and `run_command`.
- **Known symbol / identifier or small grep:** Use `rg -n` directly.
- **Quick single-file scripts (`< 25 MB` CSV/JSONL where a 1-liner shell script finishes in `< 1 s`):** Run direct local script when shell access is present.
- **Audio, Video, `1–3` Images, or Visual UI/CSS Layout Debugging:** Keep on Gemini's native multimodal `read_file`.

## 2. Direct One-Step `cf10_multicore_batch` Recipes (No Extra `describe` Call Needed)
Always pass `shared_config.input_path` or `shared_config.root_dir` (never inline `items`) and a fresh `output_sink_path` / `text_output_path` distinct from inputs. On Antigravity, delegate heavy runs to `invoke_subagent(TypeName="cf10-batch-operator", Model="flash", ...)` so batch turns stay out of main `Carbon`/`Neon`/`Pro` context.

1. **GPU & 3D-Indexed Spatial / Vector Matrix Joins (`gpu_spatial_matrix`, `>= 150,000` pairs):**
   `{"adapter":"gpu_spatial_matrix","output_sink_path":"/abs/out/matches.jsonl","shared_config":{"input_path":"/abs/points.csv","anchors_path":"/abs/anchors.csv","radius_km":6.437376,"anchor_totals_sink_path":"/abs/out/anchors_totals.jsonl"}}`
2. **Saved HTML Contact/Lead ETL & Markdown RAG Chunking (`document_chunk_extract`, `>= 10` docs):**
   - Clean deduplicated contact leads: `{"adapter":"document_chunk_extract","output_sink_path":"/abs/out/leads.sqlite","shared_config":{"root_dir":"/abs/html_pages","sink_table":"leads"}}`
   - Markdown/HTML RAG chunks: add `"sink_scope":"unique_all","sink_include_chunks":true,"chunk_chars":1000,"overlap_chars":150`.
3. **Giant or Multi-Partition Streaming Logs, NDJSON & CSV (`large_file_reduce`, `>= 50 MB` or `>= 8` partitions):**
   `{"adapter":"large_file_reduce","wire_format":"json","output_sink_path":"/abs/out/filtered.jsonl","shared_config":{"input_path":"/abs/events.jsonl","filter":{"http.status":{"min":500,"max":599}},"group_by":"service","sum_field":"latency_ms","max_groups":500,"emit":"lines","strict_parse":false}}`
   *(In `v3.2.0+`, `sink_truncated` is separate from `partial`; check `malformed_rows` and exact group `sum` values.)*
4. **Schema-Checked CSV/JSON -> Local SQLite or `< 100 KB` D1 UPSERT SQL (`d1_sql_pack` / `property_contact_etl`):**
   `{"adapter":"d1_sql_pack","force_batch":true,"output_sink_path":"/abs/out/data.sqlite","shared_config":{"input_path":"/abs/rows.csv","table":"records","normalize_contacts":false,"conflict_mode":"replace"}}`
   *(For schema-checked Slim D1 chunks, R2 `CF10PK02` 2-GET packs, or PostgreSQL binary `COPY`, use companion `cf10_db_compile` if `coreforge-cf10-db` is installed.)*
5. **Multi-Rule Repo Occurrence, Secret & Python-AST Scans (`codebase_file_scan`, `>= 50` files):**
   `{"adapter":"codebase_file_scan","force_batch":true,"output_sink_path":"/abs/out/scan.jsonl","shared_config":{"root_dir":"/abs/repo","include_hidden":true,"regex_rules":{"token":"AKIA[0-9A-Z]{16}|sk_live_[0-9a-zA-Z]{16,}"}}}`
6. **Supporting Desktop Document Folders & `4+` Image Panels (`structured_doc_extract`, `gpu_vision_ocr`):**
   `{"adapter":"structured_doc_extract","force_batch":true,"shared_config":{"root_dir":"/abs/docs","text_output_path":"/abs/out/extracted.txt","max_tokens_per_part":12000}}`
   *(Read `extracted.txt` once; inspect any `WARN`, `PARTIAL`, or `review_required_pages` flags directly against the flagged page before trusting uncertain OCR digits.)*
