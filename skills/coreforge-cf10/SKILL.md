---
name: coreforge-cf10
description: Full-spectrum local multi-core CPU SIMD + GPU batch cookbook tuned for Google Gemini 4 (Antigravity) on CoreForge 10 v3.1: PDF/scanned-PDF/DOCX/XLSX extraction & fail-closed invoice reconciliation, O(1) giant/nested-JSON/CSV log reduction, saved HTML->SQLite/JSONL leads, Markdown RAG chunking, Vision OCR text handoffs, synonym-expanded code & JSONL search, regex/AST/secret scans, CSV/JSON->SQLite & <100KB D1 UPSERT SQL, and Metal GPU spatial joins.
---

# CoreForge 10 v3.1 — Full-Spectrum Gemini 4 Cookbook (`coreforge-cf10`, Plugin `v0.4.1`)

CoreForge 10 offloads local batch work to your machine's compiled Tri-Pool engine (`data`, `publishing`, `gpu`) via the compact **2-tool `cf10-agent`** MCP surface (`196` `o200k_base` standing schema tokens, `<= 100`-token compact wire receipts, `CF10_AGENT_CLIENT=gemini-antigravity`, automatic fallback to `cf10-mcp` on `v2.2.1`).

## 1. When to Stay on Native Gemini Tools (Negative Controls)
- **`1–5` known files, `git diff`/`git log`, or code edits (`edit_file`):** Use native `read_file`, `run_command` (`git`), and `edit_file`.
- **Known symbol / function / identifier:** Use `rg -n` + short line-window `read_file` calls.
- **Existing efficient project script:** Execute the existing script directly.
- **Audio, Video, `1–3` Images, or UI/CSS Visual Layout Checks:** `.mp3`, `.mp4`, `.wav` and visual color/layout/alignment debugging stay on Gemini 4's native `read_file` multimodal reader (`audio = 25` tok/s, `video = 70` tok/frame). *(Note: Unlike `v2.2.1`, **`v3.1` DOES extract vector PDFs, scanned raster PDFs, `.docx`, and `.xlsx` locally in-process via `structured_doc_extract`**, avoiding `560` tok/page PDF context burn on `>= 2` docs or `>= 8` pages!)*
- **Below-Break-Even Skip (`routing_skip_recommended`):** Returns `executed: false`, `side_effects_performed: false`—immediately run `recommended_tool`.

## 2. Gemini v3.1 Execution Rules & Safeguards
1. **Never Paste Bulk `items` Inline & Keep Outputs Distinct from Inputs:** Pass `shared_config.root_dir` or `shared_config.input_path`. Never point `output_sink_path`, `text_output_path`, `sqlite_sink_path`, or `anchor_totals_sink_path` to any input file or existing directory (`CF-10 v3.1` fails closed pre-flight with `code="conflicting_output_paths"` and preserves all input bytes).
2. **Authoritative Local Handoff (Do NOT Double-Read Raw Images/PDFs):** When `cf10_multicore_batch` returns `OK` (or `status: "OK"`), treat the generated `text_output_path` (`.txt`), `output_sink_path` (`.sqlite`/`.jsonl`/`.csv`), `AGG`, and `GRP` lines as authoritative. Read or `sqlite3`/`rg`-query the compact output file; do **not** re-open the 20+ raw images or 200-page PDFs via `read_file` unless a specific file reported `status != "OK"` or visual layout inspection was requested.
3. **Subdirectory Scoping & Ignored Build Dirs:** Scope subdirectories via `"root_dir": "/abs/repo/subdir"` + `"include_exts": [".py", ".ts"]` (do **not** pass `"glob": "subdir/**/*.py"`). If `WARN skipped_dirs=build(...)` appears and build artifacts are intentionally requested, pass `"include_ignored_dirs": true`.
4. **Uncapped Streaming (`v3.1`) & Legacy `v2.2.1` Guardrails:** `CF-10 v3.1` removes the old `5,000`-item and `125,000`-row caps (`max_stream_items` / `allow_partial: true`, honest `partial: true` reporting) and supports `strict_parse: true` fail-closed RFC-4180 CSV / RFC-8259 JSONL validation (`WARN malformed=... lines=...` in default tolerant mode). If connected to an older `v2.2.1` binary, inspect `input_resolution.input_sliced_by_cap` (`> 5,000` items), set `"pack_chunk_rows": 100` above `125,000` rows on `d1_sql_pack`, and raise `"max_file_bytes": 67108864` when `truncated_file_count > 0`.
5. **Gemini Query-Synonym Expansion:** For `gpu_semantic_index`, expand conceptual user questions into **`5–8` technical/code synonyms** inside `shared_config.queries` (or `terms`).
6. **Subagent Offload (`cf10-batch-operator` on `Model: "flash"`):** Delegate multi-wave sweeps (`>= 50` pages, `>= 20` docs, or `>= 100` files) via `invoke_subagent(TypeName="cf10-batch-operator", Model="flash", ...)` to keep batch orchestration out of `Neon`/`Carbon`/`Pro` context.
7. **On-Demand Recipe Discovery, Zero-Restart Hot-Reload & Urgent Lane:** Call `{"adapter": "describe"}` for zero-lease compact syntax recipes, or set `"pool": "publishing"` on urgent writes during parallel `run_workflow` saturation. Plugin `v0.4.1` exports `CF10_CANONICAL_BIN="$HOME/.local/bin/cf10"` so running `install.sh` upgrades live MCP daemons in-place via `os.execv` on the next call with zero IDE restart (fallback: `~/.local/bin/cf10 run-batch --agent-client gemini-antigravity ...`).

## 3. Proven Gemini Recipes Across All 10 `CF-10 v3.1` Adapters (`cf10_multicore_batch`)

1. **PDFs, Scanned Raster PDFs, Word `.docx`, Excel `.xlsx`, & Fail-Closed Invoice ETL (`structured_doc_extract`, `>= 1` multi-page PDF/Office doc or `>= 2` files):**
   - **Multi-page PDF manual(s) / mixed docs -> clean page-indexed `.txt` handoff (pass `"force_batch": true` when `1–5` files total `>= 8` pages so file-count auto-skip does not deflect multi-page PDFs/DOCX/XLSX):**
     `{"adapter": "structured_doc_extract", "force_batch": true, "shared_config": {"root_dir": "/abs/docs", "text_output_path": "/abs/out/manuals_extracted.txt", "max_tokens_per_part": 12000}}` *(writes `===== FILE: ... | PAGE: p/N | SOURCE: native|ocr =====` at the TOP of each page in-process via PDFKit + Apple Vision OCR; search with `rg -n -B 6 "pattern" /abs/out/manuals_extracted.txt` so the enclosing `PAGE: p/N` header ABOVE each hit is shown, never the next page's header below!)*.
   - **Mixed PDF/scan/DOCX/XLSX invoices -> verified SQLite / CSV / JSONL:**
     `{"adapter": "structured_doc_extract", "shared_config": {"root_dir": "/abs/invoices", "schema_profile": "invoice", "sink_table": "invoices"}, "output_sink_path": "/abs/out/invoices.sqlite"}` *(default SQLite table `cf10_documents` when `sink_table` omitted; columns include `doc_id, vendor_or_title, doc_number, currency, subtotal_amount, tax_amount, total_amount, verified`; reconciles subtotal + tax = total to the penny and sets `verified=0` on conflicting currencies, `%`-only tax rates, or line-item discrepancies)*.
2. **Giant Single-File Nested-JSON / NDJSON / CSV / Text Log Streaming Reduction (`large_file_reduce`, `>= 5 MB` or `>= 20k` lines):**
   - **Nested JSON + numeric/range filter + inline top-10 `GRP` averages + filtered sink:**
     `{"adapter": "large_file_reduce", "shared_config": {"input_path": "/abs/service.jsonl", "filter": {"http.status": {"min": 500, "max": 599}}, "group_by": "service.name", "sum_field": "http.meta.rt_ms", "emit": "lines", "strict_parse": false}, "output_sink_path": "/abs/out/errors_5xx.jsonl"}` *(streams in `O(1)` memory; preserves CSV header byte-for-byte when `emit: "lines"`; returns inline `AGG` + `GRP` for `<= 10` groups in ~95–135 tokens)*.
3. **Saved Web Pages -> Clean Text/Leads & Markdown RAG Chunking (`document_chunk_extract`, `>= 10` items on Antigravity):**
   - **Saved HTML pages -> clean readable `.txt` handoff OR deduplicated `.sqlite`/`.jsonl` leads:**
     Pass `"text_output_path": "/abs/out/pages.txt"` for full Boilerpipe-cleaned page text, or `"output_sink_path": "/abs/out/leads.sqlite"` (`"sink_table": "vendor_leads"`) for contact extraction.
   - **Non-contact Markdown / HTML RAG chunking:** Set `"sink_scope": "unique_all", "sink_include_chunks": true, "chunk_chars": 1000, "overlap_chars": 150`.
4. **Batch Screenshot / Receipt / Terminal Text OCR (`gpu_vision_ocr`, `>= 4` PNG/JPG/WebP/TIFF panels):**
   - `{"adapter": "gpu_vision_ocr", "shared_config": {"root_dir": "/abs/panels", "uses_language_correction": false, "text_output_path": "/abs/out/ocr_panels.txt"}, "output_sink_path": "/abs/out/ocr_panels.jsonl"}` *(failed/corrupt images exit non-zero and preserve any prior existing sink/handoff file)*.
5. **Conceptual Code OR Support-Ticket JSONL/CSV Search (`gpu_semantic_index`, `>= 6` items):**
   - `{"adapter": "gpu_semantic_index", "shared_config": {"root_dir": "/abs/repo", "queries": ["rate limit token bucket quota throttle"], "top_k": 3}}` *(or `"input_path": "/abs/tickets.jsonl"` for JSONL/CSV search)*.
6. **Multi-Rule Regex Audit, Pre-Commit Hidden Secret Scan, OR Python AST Map (`codebase_file_scan`, `>= 6` files):**
   - `{"adapter": "codebase_file_scan", "shared_config": {"root_dir": "/abs/repo", "include_hidden": true, "regex_rules": {"secret": "AKIA[0-9A-Z]{16}|sk_live_[0-9a-zA-Z]{16,}"}}, "output_sink_path": "/abs/out/audit.jsonl"}` *(omit `regex_rules` + `"include_exts": [".py"], "sink_scope": "unique_all"` for Python AST class/function/syntax index)*.
7. **Any-Schema CSV/JSON -> Local SQLite OR `< 100 KB` D1 `UPSERT` SQL (`d1_sql_pack` & `property_contact_etl`):**
   - Generic non-contact CSV/JSON (`150k+` rows uncapped in `v3.1`): `{"adapter": "d1_sql_pack", "shared_config": {"input_path": "/abs/data.csv", "table": "events", "normalize_contacts": false, "conflict_mode": "replace"}, "output_sink_path": "/abs/out/events.sqlite"}` *(or `conflict_mode: "upsert"`, `conflict_target: ["id"]` -> `.jsonl` for `< 100 KB` Cloudflare D1 SQL batches)*.
   - 15-column US property/contact dedup (`>= 3,500` rows): `adapter: "property_contact_etl"`, `"normalize_contacts": true`, `"sqlite_sink_path": "/abs/out/contacts.sqlite"`.
8. **Multi-Field NDJSON/CSV Webhook & SLA Anomaly Scoring (`partner_compute`, `>= 6` events):**
   - `{"adapter": "partner_compute", "shared_config": {"input_path": "/abs/events.jsonl", "required_fields": ["req_id", "tenant_id"], "numeric_thresholds": {"latency_ms": 500.0}, "regex_rules": {"err5xx": "HTTP 50[0-9]|Traceback"}}, "output_sink_path": "/abs/out/anomalies.jsonl"}`.
9. **Metal GPU Spatial Distance Joins & Disk-Anchor Rollups (`gpu_spatial_matrix`, `>= 150,000` point-anchor pairs):**
   - `{"adapter": "gpu_spatial_matrix", "shared_config": {"input_path": "/abs/points.jsonl", "anchors_path": "/abs/anchors.json", "radius_km": 25.0, "anchor_totals_sink_path": "/abs/out/anchor_totals.jsonl"}, "output_sink_path": "/abs/out/spatial_matches.jsonl"}` *(preserves anchor names & per-anchor hit counts with zero inline anchor token cost; omit `anchors`/`anchors_path` for `N × N` self-clustering)*.
