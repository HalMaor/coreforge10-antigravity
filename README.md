# CoreForge 10 (`CF-10`) — Google Antigravity Plugin (`coreforge-cf10` `v0.5.1`)

## Companion Local Engine & Free 14-Day Full-GPU Trial (No Payment Card)

> **What this repository is:** This MIT package is the lightweight, zero-network local **MCP connector** (`0` bundled engine binaries, `0` automatic downloads on startup). Net tangible multi-core CPU SIMD + hardware GPU acceleration and context-token savings are unlocked by pairing it with the **companion local CoreForge 10 engine (`cf10`)**:
> - **macOS (Apple Silicon) & Linux (`x86_64`):** `curl -fsSL https://codeforge-cf10-hub.albatross-weather-storm-catalog.workers.dev/install.sh | sh && ~/.local/bin/cf10 ui` *(or `brew install --cask HalMaor/tap/cf10 && cf10 ui` on macOS)*
> - **Windows 10 / 11 (`x64`):** `winget install 9N8HXPTDFX46 --source msstore` then run `cf10 ui`
> - **Headless / SSH Trial Activation:** `~/.local/bin/cf10 trial` (or web setup at https://coreforge10.com/#trial)
> - **Zero-Forensics Agent & User Workload Guide:** See **[AGENTS-GUIDE.md](AGENTS-GUIDE.md)** — use `cf10_multicore_batch` for `2+`/`8+p` PDFs/DOCX/XLSX (`structured_doc_extract`), `4+` OCR images (`gpu_vision_ocr`), `5 MB+` logs/JSONL/CSV (`large_file_reduce`), `10+` HTML/MD docs (`document_chunk_extract`), `6+` file search/audits (`gpu_semantic_index`, `codebase_file_scan`), SQLite/D1 packs (`d1_sql_pack`), and `150k+` geo joins (`gpu_spatial_matrix`); leave `1–5` small files and single `rg -n` lookups to native tools. Once installed, your active MCP session detects `cf10-agent` automatically without restarting.

The local onboarding bridge uses Node.js 18 or later.

Gemini-tuned native Google Antigravity plugin bundle (`plugin.json` + `mcp_config.json` + `rules/AGENTS.md` + `skills/coreforge-cf10/SKILL.md` + `agents/cf10-batch-operator.md` + `hooks.json` + `assets/logo.svg`) driving your locally installed **CoreForge 10 (`CF-10 >= 3.1.3`, backwards-compatible with `>= 2.2.1`)** sealed engine (`CF10_AGENT_CLIENT=gemini-antigravity`).

- **Plugin Version / Engine Target:** `v0.5.1` · Tuned for `CoreForge 10 v3.1.3` (`cf10-agent` 2-tool compact surface + automatic zero-restart `CF10_CANONICAL_BIN` live engine hot-reload; automatic `cf10-mcp` fallback)
- **Qualified Native Retail Platform Today:** **macOS Apple Silicon (`darwin-arm64`, macOS 14+, Apple M4 verified)**, **Linux (`linux-x86_64`, `GLIBC <= 2.34`)**, and **Windows 10/11 (`x64` via Microsoft Store `9N8HXPTDFX46` & `winget`)** — see https://coreforge10.com/#compatibility.
- **Contract:** `accurate-ventures.cf10-plugin-contract.v1`
- **Public Signed Claims Ledgers:**
  - `v3` Per-Lane Public Ledger (`CoreForge 10 v3.1.0` benchmark baseline, never averaged across platforms): https://coreforge10.com/cf10-claims.json (`coreforge10.claims.v3`, `"edition": "public"`, SHA-256 `87b6ef6a03f51c059490d0322423779a48a5354fc78c876b8479ac598acd18ba`)
  - `v2` Baseline Ledger (`CF-10 v2.2.1`): https://coreforge10.com/cf10-claims.v2.json (`coreforge10.claims.v2`, SHA-256 `6aac60fd6431df5105a237fe07ed6fd7e6b4af640fa646743452458e60d9cac2`)

---

## 1. Gemini `v0.4.1` Optimizations Over the Constant `CF-10 v3.1` Engine

1. **Compact 2-Tool `cf10-agent` Surface (`196` `o200k_base` Schema Tokens, `-54.2%` vs 7-Tool `cf10-mcp`):** Exposes only `cf10_multicore_status` and `cf10_multicore_batch` with `50–135`-token compact wire replies (`OK`, `SINK`, `AGG`, `GRP`, `RECEIPT`), paired with a `189`-token `rules/AGENTS.md` routing table (`<= 200`-token standing budget).
2. **Zero-Restart Live Engine Hot-Reload (`CF10_CANONICAL_BIN`):** Exports `CF10_CANONICAL_BIN="$HOME/.local/bin/cf10"` so upgrading the local engine via `install.sh` automatically `os.execv` hot-reloads resident Antigravity MCP daemons in-place on the next tool call with zero IDE restart and zero dropped requests.
3. **In-Process Multimodal Document & Nested-Log Routing (`structured_doc_extract` + `large_file_reduce`):** Offloads multi-file / `>= 8`-page vector PDFs, scanned raster PDFs (local Apple Vision OCR, zero cloud calls), Word `.docx`, and multi-sheet Excel `.xlsx` (`structured_doc_extract` with fail-closed invoice arithmetic verification) plus `>= 5 MB` nested-JSON/CSV server logs (`large_file_reduce` in `O(1)` memory with dotted field filters and inline `<= 10`-group `GRP` rollups).
4. **Authoritative Local Handoff & `cf10-batch-operator` Flash Subagent:** Instructs Gemini models (`Neon`, `Carbon`, `Pro`, `Flash`, `Flash-Lite`) to treat `OK` `text_output_path` / `SINK` / `AGG` / `GRP` outputs as authoritative rather than re-opening raw images or multi-page PDFs with `read_file`, while `hooks/cf10_bulk_read_guard.py` stays silent (`{}`) on `1–5` file reads, `rg -n`, and existing scripts.

---

## 2. Prerequisites & Local Installation (`macOS Apple Silicon darwin-arm64`)

1. Install the sealed **CoreForge 10 (`CF-10 v3.1.3`)** binary at `~/.local/bin/cf10` and `~/.local/bin/cf10-agent`, and mint a **14-day (`336`-hour) full-GPU no-card evaluation trial** (human acceptance of `CF10-TERMS-EULA-1.2` required at https://coreforge10.com/#trial, in `cf10 ui`, or in an interactive terminal):

```bash
curl -fsSL https://codeforge-cf10-hub.albatross-weather-storm-catalog.workers.dev/install.sh | sh
~/.local/bin/cf10 verify-seal --require-compiled
~/.local/bin/cf10 activate --license-key cf9lic_YOUR_KEY   # or run: ~/.local/bin/cf10 ui
~/.local/bin/cf10 doctor
```

2. Install or update this Google Antigravity plugin wrapper:

```bash
# Preview planned changes without writing files
python3 scripts/install_antigravity_plugin.py --dry-run

# Install or update in ~/.gemini/config/plugins/coreforge-cf10/
python3 scripts/install_antigravity_plugin.py

# Verify installed plugin manifest, rule, skill, subagent, hook, and MCP config
python3 scripts/install_antigravity_plugin.py --check

# Uninstall only this plugin bundle (never touches config.json, sibling plugins, or user MCP servers)
python3 scripts/install_antigravity_plugin.py --uninstall
```

Manage or toggle the bundle in Antigravity Customizations (`customization://coreforge-cf10`). *(If upgrading a workstation that previously ran an earlier `cf10-multicore` local stub plugin, disable or uninstall `customization://cf10-multicore` so only `coreforge-cf10` is active.)*

---

## 3. Network & Data-Handling Disclosure

- **Privacy Notice:** https://coreforge10.com/privacy-notice/
- **Account Recovery, Seat Release & Key Rotation (No Key Needed):** https://coreforge10.com/account/
- **100% Local Engine Processing:** Zero source files, PDFs, scanned page images, Word/Excel cells, prompts, filenames, HTML pages, CSV/SQL rows, screenshots, OCR text, or local telemetry ever leave your machine during `cf10-agent`, `cf10-mcp`, or `cf10 run-batch` execution. *(Only compact results you choose to pass into an AI chat session are seen by your chosen AI model provider.)*
- **Public Binary Installer:** `curl -fsSL https://codeforge-cf10-hub.albatross-weather-storm-catalog.workers.dev/install.sh | sh`
- **License Endpoints (`2` total):**
  1. `POST /v1/license/activate` (and signed lease renewal) — binds `{license_key, machine_fingerprint_sha256, binary_version, cores_detected}` and saves `state/node_lease.signed.json` locally (`336`-hour 14-day evaluation lease from first activation).
  2. `GET /v1/license/crl` — read-only fetch of the Ed25519-signed revocation list (`0` query params, `0` user or machine identifiers sent).

---

## 4. License & Legal

- **Plugin / Extension Wrapper (this repository):** Licensed under the [MIT License](LICENSE). The MIT License applies **solely** to the plain-text plugin manifests, launcher/hook/installer scripts, rules, subagent/command definitions, and skill instructions in this repository (`0` compiled engine binaries or proprietary engine source included).
- **CoreForge 10 Engine (`cf10` / `cf10-agent` / `cf10-mcp`):** Separately installed proprietary compiled software governed by the **CoreForge 10 Terms of Service & End-User License Agreement (`CF10-TERMS-EULA-1.2`, SHA-256 `cc9b956334244dffd2a92f3ef6a37eede904847a81f2e3adc483e1c332e210b3`)** at https://coreforge10.com/terms/ (raw Markdown: https://coreforge10.com/cf10-terms-and-eula-v1.md) and Privacy Notice at https://coreforge10.com/privacy-notice/ — **not** licensed under the MIT License. Automated AI agents cannot accept the EULA on a human user's behalf.
- **Qualified Native Retail Platform Today:** **macOS Apple Silicon (`darwin-arm64`, macOS 14+, Apple M4 verified)**; native Linux and Windows retail packages are held until clean-machine qualification completes (https://coreforge10.com/#compatibility).
- **Copyright, Corporate Entity & Trademarks:** `© 2026 Accurate Ventures, LLC (CoreForge 10™; commercial distribution transitioning to CoreForge 10 LLC effective January 1, 2027). All Rights Reserved. U.S. Patent Pending.` `CoreForge 10™` and `CodeForge 10™` are trademarks of Accurate Ventures, LLC. No trademark rights are granted by the wrapper license. Key-free account recovery & seat release: https://coreforge10.com/account/ · Support: `admin@coreforge10.com`.
