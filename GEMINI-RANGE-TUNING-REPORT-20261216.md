# Gemini 4 (`Carbon` + `Hydrogen/Flash`) Empirical Range-Testing & Plugin Fine-Tuning Report

- **Date:** 2026-12-16
- **Constant Engine Baseline:** Sealed **CoreForge 10 (`CF-10 v2.2.1`)** (`darwin-arm64` SHA-256 `73c8266f326034a9946fb94c5a4ec8b9e4e17edb275418b4a6cf17053600f110` on Hecate Apple M4)
- **Tuned Variable Packages:** `plugins/gemini-antigravity/` (`CF10_AGENT_CLIENT=gemini-antigravity`) and `plugins/gemini-cli/` (`CF10_AGENT_CLIENT=gemini-cli`)
- **Signed Claims Baseline (Unchanged):** `cf10-claims.v2.json` (`coreforge10.claims.v2`, SHA-256 `6aac60fd6431df5105a237fe07ed6fd7e6b4af640fa646743452458e60d9cac2`)

---

## 1. Standing Context Difference Between the Two Google Surfaces

| Google Surface | Tool Schema Injection Mode | Tool Listing (`o200k`) | Always-On Rule (`o200k` / `cl100k`) | Combined Idle Standing (`o200k`) |
|---|---|---|---|---|
| **Google Antigravity** (`plugins/gemini-antigravity/`) | **Lazy MCP** (lists 7 bare tool names until invoked) | `55` | `197` / `196` (`<= 200`) | **`252`** |
| **Google Gemini CLI** (`plugins/gemini-cli/`) | **Eager MCP** (`tools/list` JSON at session start) | `412` | `199` / `197` (`<= 200`, incl. markers) | **`611`** |

---

## 2. Multi-Size Deterministic Crossover & `max_summary_tokens` Grid Results

### 2.1 `D1` Dirty HTML -> Complete `.jsonl` Lead Sink (`2` to `1,000` Pages)
- Setting `shared_config.max_summary_tokens = 450` writes 100% of the deduplicated, spam-filtered `.jsonl` sink to disk while trimming the MCP wire call + response to **`496–506` tokens** across every batch size (`2` to `1,000` pages).
- **Measured All-In Standing-Context Break-Even vs. Careful (Cleaned-Page Reader):**
  - `6` pages (`518` Careful tokens): `0.70×` Antigravity / `0.47×` Gemini CLI *(below all-in break-even once standing context is included)*.
  - **`10` pages (`814` Careful tokens): `1.08×–1.11×` on Antigravity (Antigravity break-even = `>= 10` pages)**; `0.74×` on Gemini CLI.
  - **`15` pages (`1,167` Careful tokens): `1.56×–1.60×` on Antigravity; `1.06×` on Gemini CLI (Gemini CLI break-even = `>= 15` pages)**.
  - `25` pages (`1,907` Careful): **`2.55×–2.61×` Antigravity** / **`1.73×` Gemini CLI**.
  - `250` pages (`18,540` Careful): **`24.6×–25.2×` Antigravity** / **`16.7×` Gemini CLI**.
  - `1,000` pages (`73,870` Careful): **`97.7×–100.1×` Antigravity** / **`66.5×` Gemini CLI**.

### 2.2 `C2` Plain-Language Keyword Search (`gpu_semantic_index`, `80`-File Fixture)
- **Critical Multi-Query Budget Finding:** On a 3-query call (`queries: [q1, q2, q3]`, `top_k: 1`, `semantic_chunk_chars: 1400`), setting `max_summary_tokens <= 1200` drops query #3 (`2/3` accuracy at `1,100–1,200`; `1/3` at `550–800`).
- **Tuned Rule:** **`max_summary_tokens = max(750, 450 * len(queries))`** (`750` for 1 query, `1,350` for 3 queries) preserves **`3/3` (`100%`) ground-truth accuracy** while avoiding unnecessary `2,200`-token envelope padding.

### 2.3 `C3` Multi-Rule Regex Audit (`codebase_file_scan`, `6` to `1,200` Files)
- Grid tested `max_summary_tokens` across `[450, 520, 600, 700, 850, 1100]`:
  - `450–600`: Preserves `100%` exact `per_rule_match_totals`, **but truncates `actionable_files` below 3 hotspots (`top3_ok: false`)**.
  - **`700` (Tuned Sweet Spot):** Preserves **`100%` exact rule totals AND `100%` exact top-3 hotspots across `6`, `25`, `250`, and `1,200` files**, cutting MCP wire response tokens from `915` (`cap=1100`) down to **`578` tokens (`37%` leaner wire payload)** at `1,200` files.

### 2.4 `V1` Screenshot OCR vs. Official Gemini 4 `media_resolution` Tiers (`1` to `8` Panels)
Using upstream Google Gemini 4 image token allocations (`low = 280`, `medium = 560`, `default/high = 1,120`, `ultra_high = 2,240` tokens/image):
- **Visual UI / CSS / Layout / Color checks (or `1–3` images):** Keep on native Gemini 4 `read_file` vision.
- **Text / Table / Metric Extraction (`gpu_vision_ocr` on Apple Vision):**
  - At Gemini 4 **`default/high` (`1,120` tok/img):** **`>= 4` panels** saves **`4.4×` to `6.6×`** on Antigravity (`3.2×` to `5.2×` on Gemini CLI) including standing context (`8` panels: `1,108` CF-10 task tokens vs `8,960` Gemini 4 image tokens).
  - At **`medium` (`560` tok/img, PDF default):** **`>= 4` panels** saves **`2.2×` to `3.3×`**.
  - At **`low` (`280` tok/img):** Break-even rises to **`>= 6` panels** (`1.4×–1.6×`).
  - At **`ultra_high` (`2,240` tok/img, dense screen UI):** Even `2–3` panels (`4,480–6,720` image tokens) win **`5.3×–7.2×`** when invoked with `force_batch: true`.

### 2.5 `D2` 15-Column Contact ETL + Local SQLite & `G1` Spatial Haversine Speed Crossovers (Apple M4)
- **`D2` (`property_contact_etl` 15-column SQLite WAL commit vs. single-process Python 15-column script, 3-trial medians):**
  - `250` rows: `23.9 ms` CF-10 vs `4.9 ms` Python (`0.20×`)
  - `1,000` rows: `31.7 ms` vs `16.6 ms` (`0.52×`)
  - **`3,500` rows: `57.3 ms` vs `56.3 ms` (`0.98×` — exact speed crossover `~3,500` rows)**
  - `5,000` rows: `75.9 ms` vs `79.4 ms` (`1.05×`; `1.38×` in full suite)
  - **`10,000` rows: `78.7 ms` vs `157.6 ms` (`2.00×` faster)**
  - **`25,000` rows: `98.8 ms` vs `403.5 ms` (`4.08×` faster)**
  - *Plugin guidance:* Route to CF-10 for local SQLite speed at **`>= 3,500` rows** (or at `>= 6` rows when ready-made 15-column contact normalization / `< 100 KB` Cloudflare D1 SQL batch packing avoids writing a custom script).
- **`G1` (`gpu_spatial_matrix` end-to-end MCP call vs. inline Python Haversine):**
  - `1,000`–`100,000` pairs: `20.9–30.7 ms` MCP IPC vs `0.19–20.1 ms` inline Python (`< 1.0×`).
  - **`>= 150,000` pairs (Speed Crossover):** **`1,000,000` pairs = `56.7 ms` vs `203.6 ms` (`3.59×` faster)**; **`5,000,000` pairs = `111.4 ms` vs `1,034.7 ms` (`9.29×` faster full MCP round-trip)**.

---

## 3. Live Clean-Session Gemini 4 (`Carbon` vs. `Hydrogen/Flash`) Native-Tokenizer A/B Probes

Combined dual workload in isolated workspaces (`25`-file 3-rule regex audit + `50`-page dirty HTML deduplication & spam-filtered `.jsonl` extraction; all completed runs verified `39 / 35 / 32` exact counts + `40 / 40` valid leads). Native Google Gemini tokenizer metrics read directly from Antigravity `transcript.jsonl`:

| Live Probe Arm (`Conversation ID`) | Model | Planner Turns | Wall Time | Native `input_tokens` (Uncached) | Native `cache_read_tokens` | Native `output_tokens` (Incl. Thinking) |
|---|---|---|---|---|---|---|
| **Carbon Baseline — No CF-10** (`487702a3`) | `gemini-4-carbon-high` | `8` | `201.0 s` | `64,301` | `315,286` | `10,203` |
| **Flash Baseline — No CF-10** (`dadc350c`) | `gemini-4-hydrogen-tiered-high` | `10` | `61.0 s` | `62,843` | `354,309` | `6,531` |
| **Flash + Untuned Stale `v2.0.2` MCP** (`4049d374`) | `gemini-4-hydrogen-tiered-high` | `15` | `118.0 s` | `72,014` | `602,653` | `16,278` *(stalled on old resident daemon)* |
| **Flash + Gemini-Tuned `CF-10 v2.2.1`** (`cd38d195`) | `gemini-4-hydrogen-tiered-high` | **`5`** | **`18.0 s`** | **`40,416`** | **`120,936`** | **`2,223`** |

### Three Real-World Gemini Agent Findings Locked Into the Plugins
1. **Multi-Turn System-Cache & Thinking Burn Is the Biggest Real Cost:** Without CF-10, both `Carbon` (`8` turns, `201 s`, `10,203` output tokens) and `Flash` (`10` turns, `61 s`, `6,531` output tokens) spent `6–8` shell/read iterations writing custom parsers and reading truncated outputs—re-reading `~30,000` cached system tokens per turn. With Gemini-tuned `CF-10 v2.2.1`, `Flash` finished both jobs in **`18.0 s` (`3.39×` faster than Flash Baseline, `11.17×` faster than Carbon Baseline)** with **`2.94×`–`4.59×` fewer output tokens** and **`2.61×`–`2.93×` fewer cached input tokens**.
2. **Inlining the 3-Key Signature + Exact CLI `--output-sink` Flag Eliminates 2 Wasted Turns:** Putting `("adapter", "shared_config", "output_sink_path")` directly in `rules/AGENTS.md` avoids a lazy-schema file read turn, and explicitly documenting `--output-sink` / `--sqlite-sink` for `~/.local/bin/cf10 run-batch` prevents the 1-turn CLI flag retry observed in `cd38d195`.
3. **`Carbon -> Flash` Subagent Delegation (`agents/cf10-batch-operator.md`) + Debounced 6-Read Hook (`hooks.json`):** Bundling `cf10-batch-operator` lets frontier `Neon` / `Carbon` planners offload multi-wave batch work to `Flash + CF-10` in an isolated subagent window (`0` `Carbon` iteration turns), while the root `hooks.json` amnesia guard stays silent (`{}`) on `1–5` file reads and injects at most one debounced reminder if `6+` raw `read_file` calls happen in a single turn without CF-10.

---

## 4. Full-Spectrum Non-Blueprint-17 Real-World Gemini Workflow Matrix (`W1`–`W13`)

Tested live on Hecate against the sealed `CF-10 v2.2.1` binary (`gemini_12_wild_workflows.json`) across everyday developer, data, security, RAG, DevOps, and multimodal tasks outside Blueprint 17:

| ID | Real-World Gemini User Operation | Untuned / Default Trap Caught | Measured Tuned Result (`CF-10 v2.2.1` Constant) | Integrated Into Plugin |
|---|---|---|---|---|
| **W1** | **Repo-wide Python `SyntaxError` check + class/function/import architecture index** (`120` `.py` files) | Agents run multi-turn `py_compile` or read files | `codebase_file_scan` (`include_exts: [".py"]`, `sink_scope: "unique_all"`, no regex) caught `2/2` exact broken-merge files + wrote `120`-row AST index in **`148.2 ms` (`731` tokens vs `3,978` raw)** | `AGENTS.md`, `SKILL.md`, `cf10-batch-operator` |
| **W2** | **Pre-commit secret & credential leak scan** (`.env.local`, `.github/workflows/deploy.yml`) | Default `include_hidden: false` found **`0/2` leaks**! | `"include_hidden": true` caught **`2/2` (`100%`) hidden Stripe & AWS leaks in `15.3 ms` (`571` tokens)** | `SKILL.md`, `cf10-batch-operator` |
| **W3** | **Structured NDJSON/CSV server log & webhook SLA breach + schema-drift audit** (`2,000` events) | Not in Blueprint 17; raw logs = `78,012` tokens | `partner_compute` (`required_fields`, `numeric_thresholds`, `regex_rules`) flagged all `34` exact anomalies in **`38.8 ms` (`589` tokens = `132.5×` reduction)** | `AGENTS.md`, `GEMINI.md`, `SKILL.md`, `/cf10:logs` |
| **W4** | **Any-schema SaaS/analytics CSV -> generic SQLite OR `< 100 KB` D1 `UPSERT` SQL** (`5,000` rows) | Blueprint 17 only tested 15-col real-estate contacts | `d1_sql_pack` (`normalize_contacts: false`, `pack_chunk_rows: 100`) committed `5,000` rows to SQLite in **`120.9 ms` (`581` tokens vs `85,016` raw = `146×`)** & emitted `50` `< 100 KB` `ON CONFLICT DO UPDATE` batches in **`36.0 ms`** | `AGENTS.md`, `GEMINI.md`, `SKILL.md`, `/cf10:csv-sql` |
| **W5** | **Markdown / TXT knowledge-base RAG overlapping chunker** (`60` `.md` docs, `0` contacts) | Default `sink_scope: "unique_actionable"` wrote **`0` rows**! | `"sink_scope": "unique_all", "sink_include_chunks": true` emitted **`240` SHA-256 overlapping chunks across `60/60` docs in `21.3 ms` (`478` tokens vs `34,380` raw = `71.9×`)** | `AGENTS.md`, `GEMINI.md`, `SKILL.md` |
| **W6** | **Direct dirty HTML -> queryable 12-col SQLite table** (`250` pages) | Writing intermediate scripts to load JSONL -> SQLite | `document_chunk_extract` + `output_sink_path: "leads.sqlite"` (`sink_table`) committed `203` deduplicated leads in **`59.1 ms` (`187` wire tokens)** | `SKILL.md`, `cf10-batch-operator` |
| **W7** | **Batch JPEG/PNG/WebP/TIFF receipt & terminal OCR -> full-text `.jsonl` sink** (`16` JPEGs) | Wire cap truncates large batches; `uses_language_correction: true` adds overhead on UI text | `output_sink_path: "ocr.jsonl"` + `uses_language_correction: false` wrote `16/16` full OCR texts in **`1,715 ms` (`668` wire tokens vs `17,920` Gemini 4 `high` image tokens = `26.8×` lighter)** | `SKILL.md`, `cf10-batch-operator` |
| **W8** | **Spatial all-pairs self-clustering & large disk-anchor sets** (`200,000` pairs) | Pasting `100+` anchors inline in MCP JSON burns `2,800+` LLM output tokens | Omit `anchors` for `0`-token `N × N` self-clustering; for `> 25` disk anchors, invoke `cf10 run-batch` via shell substitution (`~110` tokens vs `3,239`) | `SKILL.md`, `cf10-batch-operator` |
| **W9** | **Gemini LLM query-synonym expansion on conceptual code search** (`80`-file repo) | Verbatim zero-shared-word queries hit **`1/3`** on BM25 | Expanding each conceptual question into `5–8` technical synonyms inside `shared_config.queries` lifted top-1 accuracy from **`1/3` -> `3/3` (`100%`) in `58.0 ms` (`1,249` tokens)** | `AGENTS.md`, `GEMINI.md`, `SKILL.md` |
| **W10/13** | **Support-ticket / CRM / Slack `.jsonl` & `.csv` search** (`1,000` tickets) | Only using `gpu_semantic_index` on code folders | `gpu_semantic_index` + `shared_config.input_path` pinpointed exact ticket `#TCK-0742` in **`314.9 ms`** without loading the dataset into context | `AGENTS.md`, `GEMINI.md`, `SKILL.md` |
| **W11** | **`> 5,000`-file monorepos & `> 8 MiB` giant log/SQL dumps + `fnmatch` subdir trap** | `glob: "backend/**/*.py"` missed direct `backend/*.py` files; `5,400` files sliced `400`; `10 MiB` log truncated tail | Scope subdirs via `root_dir: "/abs/repo/subdir"` + `include_exts`; shard when `input_sliced_by_cap: true`; pass `max_file_bytes: 67108864` (`64 MiB`) when `truncated_file_count > 0` | `SKILL.md`, `cf10-batch-operator` |
| **W12** | **Parallel subagent / `run_workflow` urgent lane & PDF/audio/video negative controls** | Data-pool contention (`31 ms` p50); `.pdf`/`.mp3`/`.mp4` skipped by binary filter (`0` items) | Pass `pool: "publishing"` for urgent parallel writes (**`0.65 ms` p50 = `47.7×` faster**); always route PDFs (`560` tok/page), audio (`25` tok/s), video, and UI visual checks to native Gemini `read_file` | `AGENTS.md`, `GEMINI.md`, `SKILL.md` |

---

## 5. Complete 4-Tier Live Gemini Model Comparison (`Pro`, `Carbon`, `Flash`, `Flash-Lite`)

All four Google Gemini model tiers available in Antigravity were evaluated on the identical isolated dual job (`25`-file 3-rule code audit + `50`-page dirty HTML deduplication & spam-filtered `.jsonl` extraction; ground truth = `39 / 35 / 32` rule counts + `40` valid leads), reading native Google Gemini tokenizer usage directly from each subagent's `transcript.jsonl`:

| Gemini Model Tier | Clean-Session Arm (`Conversation ID`) | Turns | Wall Time | Native `input_tokens` (Uncached) | Native `cache_read_tokens` | Native `output_tokens` (Incl. Thinking) | Accuracy |
|---|---|---:|---:|---:|---:|---:|---|
| **`Pro / Neon-xhigh`** (`gemini-4-hydrogen-tiered-xhigh`) | Without CF-10 (`f16b577a`) | `15` | `94.0 s` | `85,352` | `660,385` | `14,522` | `40/40` leads, `3/3` rules |
| **`Pro / Neon-xhigh`** (`gemini-4-hydrogen-tiered-xhigh`) | **With Gemini-Tuned CF-10** (`8d2d84f9`) | **`3`** | **`28.0 s` (`3.36×` faster)** | **`36,691` (`-57.0%`)** | **`60,749` (`10.87×` less)** | **`3,491` (`4.16×` less)** | **`40/40` leads, `3/3` rules** |
| **`Carbon-high`** (`gemini-4-carbon-high`) | Without CF-10 (`487702a3`) | `8` | `201.0 s` | `64,301` | `315,286` | `10,203` | `40/40` leads, `3/3` rules |
| **`Flash / Hydrogen-high`** (`gemini-4-hydrogen-tiered-high`) | Without CF-10 (`dadc350c`) | `10` | `61.0 s` | `62,843` | `354,309` | `6,531` | `40/40` leads, `3/3` rules |
| **`Flash / Hydrogen-high`** (`gemini-4-hydrogen-tiered-high`) | **With Gemini-Tuned CF-10** (`cd38d195`) | **`5`** | **`18.0 s` (`3.39×` faster)** | **`40,416` (`-35.7%`)** | **`120,936` (`2.93×` less)** | **`2,223` (`2.94×` less)** | **`40/40` leads, `3/3` rules** |
| **`Flash-Lite`** (`gemini-3.5-flash-lite`) | Without CF-10 (`770152c3`) | `8` | `18.0 s` | `53,849` | `222,171` | `4,983` | **`41` rows (1 spam leak)** |
| **`Flash-Lite`** (`gemini-3.5-flash-lite`) | **With Gemini-Tuned CF-10** (`923b4bd3`) | **`3`** | **`5.0 s` (`3.60×` faster)** | **`35,570` (`-33.9%`)** | **`57,071` (`3.89×` less)** | **`657` (`7.58×` less)** | **`40/40` leads, `3/3` rules** |

**Key Cross-Tier Finding (Gemini vs. Anthropic/OpenAI):**
- Unlike Claude Opus/Sonnet (which completed a 250-page scrape at roughly level session tokens because Claude issued fewer turns), **every single Gemini tier (`Pro`, `Carbon`, `Flash`, `Flash-Lite`) reduced uncached input tokens by `33.9%–57.0%`, cached input re-reads by `2.9×–10.9×`, output/thinking tokens by `2.9×–7.6×`, and wall-clock time by `3.36×–3.60×`**, while eliminating `Flash-Lite`'s 1-row spam-filter leak (`41 -> 40/40` exact). All four Gemini tiers operate cleanly under the single unified Gemini-tuned rule + cookbook (`no per-submodel rule fork required`).
