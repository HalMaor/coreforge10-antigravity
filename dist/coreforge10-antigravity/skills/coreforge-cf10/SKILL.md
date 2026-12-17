---
name: coreforge-cf10
description: Full-spectrum local multi-core CPU SIMD + GPU batch cookbook tuned for Google Gemini 4 (Antigravity): synonym-expanded code & JSONL/ticket search, regex/Python-AST/hidden-secret scans, dirty HTML->SQLite/JSONL leads, Markdown RAG chunking, any-schema CSV/JSON->SQLite & <100KB D1 UPSERT SQL, NDJSON log/SLA audits, Vision OCR, and spatial joins.
---

# CoreForge 10 v2.2.1 — Full-Spectrum Gemini 4 Cookbook (`coreforge-cf10`)

CoreForge 10 offloads local batch work to your machine's compiled Tri-Pool engine (`data`, `publishing`, `gpu`) via `cf10-mcp` (`CF10_AGENT_CLIENT=gemini-antigravity`).

## 1. When to Stay on Native Gemini Tools (Negative Controls)
- **`1–5` known files, `git diff`/`git log`, or code edits (`edit_file`):** Use native `read_file`, `run_command` (`git`), and `edit_file`.
- **Known symbol / function name:** Use `rg -n` + short line-window `read_file` calls.
- **Existing efficient project script:** Execute the existing script directly.
- **PDFs, Audio, Video, or UI/CSS Visual Layout Checks:** `.pdf`, `.mp3`, `.mp4`, `.wav` are skipped by CF-10's binary filter—always use Gemini 4's native `read_file` multimodal reader (`PDF medium = 560` tok/page, `audio = 25` tok/s, `video = 70` tok/frame) and keep UI/color/alignment inspection on native Gemini vision (`1–3` images also stay native).
- **Below-Break-Even Skip (`routing_skip_recommended`):** Returns `executed: false`, `side_effects_performed: false`—immediately run `recommended_tool`.

## 2. Gemini-Specific Execution Rules & Safeguards
1. **Never Paste Bulk `items` Inline:** Always pass `shared_config.root_dir` or `shared_config.input_path` (`.json`, `.jsonl`, `.ndjson`, `.csv`).
2. **Gemini LLM Query-Synonym Expansion (`1/3 -> 3/3` Discovery Lift):** `gpu_semantic_index` uses deterministic BM25 CountSketch matching (not neural embeddings). Expand every conceptual user question into **`5–8` technical/code synonyms** inside `shared_config.queries` and set `max_summary_tokens: max(750, 450 * len(queries))`.
3. **Subdirectory Scoping (`fnmatch` Guard):** Scope subdirectories via `"root_dir": "/abs/repo/subdir"` + `"include_exts": [".py", ".ts"]`—do **not** pass `"glob": "subdir/**/*.py"`, because Python `fnmatch` omits direct `subdir/*.py` files.
4. **Monorepo `> 5,000`-File, `> 125,000`-Row CSV, Empty-Dir, & `> 8 MiB` File Guards:** Check `input_resolution.input_sliced_by_cap` (`true` above `5,000` items -> shard by subdirectory or slice); on `d1_sql_pack` CSV/JSONL loads above `125,000` rows, set `"pack_chunk_rows": 100` (up to `250`, since `5,000` chunks × `25` default = `125k` rows); if an empty/filtered folder returns `0` resolved items (`routing_skip_recommended` or `items must contain 1..5000 records`), treat it as empty/unsupported-ext (not a license error); and when `truncated_file_count > 0` (`> 8 MiB`), raise `"max_file_bytes": 67108864` (`64 MiB`).
5. **Urgent Parallel Lane (`pool: "publishing"`):** During parallel `run_workflow` / multi-subagent waves saturating the `data` pool, set `"pool": "publishing"` on urgent writes/checks (`0.65 ms` p50 vs `31 ms` contended).
6. **Hot-Upgrade Stale MCP Fallback:** If a resident IDE MCP process predates `2.2.1` (`mcp_reload_recommended: true`), run `~/.local/bin/cf10 run-batch --enforce-routing-skip --agent-client gemini-antigravity --adapter <name> --shared-config '<json>' [--output-sink /abs/out.jsonl]`.
7. **Subagent Offload (`cf10-batch-operator` on `Model: "flash"`):** Delegate multi-wave sweeps (`>= 50` pages or `>= 100` files) via `invoke_subagent(TypeName="cf10-batch-operator", Model="flash", ...)` to keep batch payloads out of `Neon`/`Carbon` context.

## 3. Proven Gemini Recipes Across All 8 Adapters (`cf10_multicore_batch`)

1. **Conceptual Code OR Support-Ticket / CRM JSONL/CSV Search (`gpu_semantic_index`, `>= 6` items):**
   - Repo: `{"adapter": "gpu_semantic_index", "shared_config": {"root_dir": "/abs/repo", "queries": ["trial clock rollback monotonic tamper lease expire"], "top_k": 1, "semantic_chunk_chars": 1400, "max_summary_tokens": 750}}` *(scale cap by `max(750, 450 * len(queries))`)*
   - JSONL/CSV records (`{"id","text"}`): pass `"input_path": "/abs/tickets.jsonl"` instead of `root_dir`.
2. **Multi-Rule Regex Audit, Pre-Commit Hidden Secret Scan, OR Python AST Architecture Map (`codebase_file_scan`, `>= 6` files):**
   - Multi-rule audit: `{"adapter": "codebase_file_scan", "shared_config": {"root_dir": "/abs/repo", "regex_rules": {"todo": "TODO:"}, "max_summary_tokens": 700}}`
   - **Pre-commit secret/credential scan (`.env*`, `.github/workflows/*`):** MUST add `"include_hidden": true` (default `false` skips hidden dotfiles!).
   - **Repo-wide Python `SyntaxError` check + class/function/import index:** Omit `regex_rules`, set `"include_exts": [".py"], "sink_scope": "unique_all", "max_summary_tokens": 700`, `"output_sink_path": "/abs/arch_index.jsonl"`.
3. **Dirty HTML -> `.jsonl` OR Indexed SQLite Table, AND Markdown RAG Chunking (`document_chunk_extract`, `>= 10` items on Antigravity):**
   - HTML leads -> `.jsonl` or `.sqlite`: `{"adapter": "document_chunk_extract", "shared_config": {"input_path": "/abs/pages.json", "sink_table": "vendor_leads", "max_summary_tokens": 450}, "output_sink_path": "/abs/leads.sqlite"}` *(or `.jsonl`)*.
   - **Markdown / Docs RAG Knowledge-Base Chunking (non-contact docs):** MUST set `"sink_scope": "unique_all", "sink_include_chunks": true, "chunk_chars": 1000, "overlap_chars": 150` (default `unique_actionable` drops docs without emails/phones!).
4. **Any-Schema CSV/JSON -> Local SQLite OR `< 100 KB` D1 `UPSERT` SQL (`d1_sql_pack` & `property_contact_etl`):**
   - **Generic CSV/JSON (orders, analytics, inventory — non-contact!):** `{"adapter": "d1_sql_pack", "shared_config": {"input_path": "/abs/data.csv", "table": "my_table", "normalize_contacts": false, "conflict_mode": "upsert", "conflict_target": ["id"], "pack_chunk_rows": 100, "max_summary_tokens": 500}, "output_sink_path": "/abs/upserts.jsonl"}` *(or `output_sink_path: "/abs/db.sqlite"` with `conflict_mode: "replace"` to load straight into SQLite!)*.
   - **15-column US property/contact normalization (`>= 3,500` rows for local SQLite speed win):** Use `adapter: "property_contact_etl"`, `"normalize_contacts": true`, `"sqlite_sink_path": "/abs/contacts.sqlite"`.
5. **Server/API NDJSON/CSV Log, Webhook & Telemetry SLA Anomaly Audit (`partner_compute`, `>= 6` events):**
   - `{"adapter": "partner_compute", "shared_config": {"input_path": "/abs/events.jsonl", "required_fields": ["req_id", "tenant_id"], "numeric_thresholds": {"latency_ms": 500.0}, "regex_rules": {"err5xx": "HTTP 50[0-9]|Traceback|Deadlock"}, "max_summary_tokens": 600}, "output_sink_path": "/abs/audited.jsonl"}` *(anomalies in sink have `score < 100` or non-empty `missing_fields` / `threshold_breaches` / `matched_rules`)*.
6. **Batch Screenshot / Receipt / Terminal Text OCR (`gpu_vision_ocr`, `>= 4` PNG/JPG/WebP/TIFF panels):**
   - `{"adapter": "gpu_vision_ocr", "shared_config": {"root_dir": "/abs/panels", "uses_language_correction": false, "max_summary_tokens": 600}, "output_sink_path": "/abs/ocr_full.jsonl"}` *(keep `uses_language_correction: false` for fast UI/receipts/code; set `true` only for noisy scanned prose; for `>= 8` images always pass `output_sink_path` so zero panel text is truncated)*.
7. **Spatial Distance Joins & All-Pairs Self-Clustering (`gpu_spatial_matrix`, `>= 150,000` point-anchor pairs):**
   - Omit `anchors` for zero-token `N × N` self-distance deduplication/clustering; support `min_corroborating_hits` & `min_anchor_value`.
   - If `> 25` anchors live on disk (`anchors.json`), invoke `~/.local/bin/cf10 run-batch` via shell substitution reading `anchors.json` directly from disk rather than pasting hundreds of anchors through LLM output tokens.
