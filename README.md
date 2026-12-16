# CoreForge 10 (`CF-10`) — Google Antigravity Plugin (`coreforge-cf10`)

Gemini-tuned native Google Antigravity plugin bundle (`plugin.json` + `mcp_config.json` + `rules/AGENTS.md` + `skills/coreforge-cf10/SKILL.md` + `agents/cf10-batch-operator.md` + `hooks.json` + `assets/logo.svg`) driving your locally installed **CoreForge 10 (`CF-10 >= 2.2.1`)** sealed engine (`CF10_AGENT_CLIENT=gemini-antigravity`).

- **Contract:** `accurate-ventures.cf10-plugin-contract.v1` (`20-CF10-PLUGIN-INTEGRATION-CONTRACT.md`)
- **Publisher / Licensor:** Accurate Ventures LLC (`CoreForge 10 LLC` — https://coreforge10.com)
- **Signed Claims Source:** `cf10-claims.v2.json` (`coreforge10.claims.v2`, SHA-256 `6aac60fd6431df5105a237fe07ed6fd7e6b4af640fa646743452458e60d9cac2`)
- **Gemini Empirical Range-Tuning Receipt:** `GEMINI-RANGE-TUNING-REPORT-20261216.md`

---

## 1. Gemini-Specific Optimizations Over the Constant `CF-10 v2.2.1` Engine

1. **Lazy-Schema Turn Saver (`197` `o200k_base` rule tokens + `55` lazy tool-listing tokens = `252` idle tokens):** Inlines the 3-key `cf10_multicore_batch` signature and measured Gemini break-evens (`>= 10` HTML pages at `cap=450`, `>= 6` audit files at `cap=700`, `>= 6` keyword files at `cap=max(750, 450*queries)`, `>= 3,500` rows for local SQLite speed, `>= 150k` pairs for Metal spatial joins).
2. **`cf10-batch-operator` Background Subagent (`agents/cf10-batch-operator.md`):** Unlike Antigravity's built-in read-only `research` subagent (which has no MCP access), `Neon` / `Carbon` planners can delegate large sweeps to `cf10-batch-operator` on `Model: "flash"` (`18.0 s` & `2,223` `Flash` output tokens measured vs `201.0 s` & `10,203` `Carbon` output tokens without CF-10 on the dual `25`-file + `50`-page live probe).
3. **Debounced 6+ Raw-Read Amnesia Guard (`hooks.json` + `hooks/cf10_bulk_read_guard.py`):** Zero interference (`{}`) on `1–5` file reads, `rg -n`, or existing scripts; injects at most one debounced `PreInvocation` reminder per turn if an agent reads `6+` separate files in a row without touching CF-10.
4. **Gemini 4 Multimodal Split & Hot-Upgrade CLI Fallback:** Routes UI/CSS/layout debugging (and `1–3` images) to native Gemini 4 `read_file` vision while offloading `>= 4` text/table screenshots to `gpu_vision_ocr`, and includes an automatic `~/.local/bin/cf10 run-batch --output-sink` fallback if a resident IDE MCP daemon predates an upgraded binary on disk.

---

## 2. Prerequisites & Local Installation

Install the sealed **CoreForge 10 (`CF-10 >= 2.2.1`)** binary at `~/.local/bin/cf10` and `~/.local/bin/cf10-mcp` (72-hour local trial or active `Ed25519` license key via https://coreforge10.com):

```bash
~/.local/bin/cf10 status
~/.local/bin/cf10 verify-seal
```

```bash
# Preview planned changes without writing files
python3 scripts/install_antigravity_plugin.py --dry-run

# Install into ~/.gemini/config/plugins/coreforge-cf10/ (or --home /tmp/sandbox for isolated testing)
python3 scripts/install_antigravity_plugin.py

# Verify installed plugin manifest, rule, skill, subagent, hook, and MCP config
python3 scripts/install_antigravity_plugin.py --check

# Uninstall only this plugin bundle (never touches config.json, sibling plugins, or user MCP servers)
python3 scripts/install_antigravity_plugin.py --uninstall
```

Manage or toggle the bundle in Antigravity Customizations (`customization://coreforge-cf10`). *(If upgrading a developer workstation that previously ran an earlier `cf10-multicore` local stub plugin or standalone `cf10-multicore` MCP server entry, disable `customization://cf10-multicore` so only `coreforge-cf10` is active.)*

---

## 3. Publishing to Google Antigravity Partner Marketplace

1. Sync this open wrapper directory (`plugins/gemini-antigravity/`, zero compiled binaries or engine source) to its dedicated public wrapper repository (`HalMaor/coreforge10-antigravity`).
2. Validate strictly with the Antigravity CLI: `agy plugin validate --strict .`
3. Users can install immediately via `agy plugin install <repo-or-path>`, while submitting the repository through the **Antigravity Marketplace Partner Intake** (`Developer Tools` shelf; external local `cf10-mcp` binary dependency clearly disclosed) lists `antigravity-plugins-partners/plugin/coreforge-cf10` for 1-click `<plugin-card>` installation.

---

## 4. Network & Data-Handling Disclosure (`21-CF10-ENGINE-HUB-DATA-DISCLOSURE-AND-GIT-INSTALL-GUIDE.md`)

- **Privacy Notice:** https://coreforge10.com/privacy/
- **100% Local Processing:** Zero source files, prompts, filenames, HTML pages, CSV/SQL rows, screenshots, OCR text, or local telemetry ever leave your machine during `cf10-mcp` or `cf10 run-batch` execution.
- **Public Binary Installer:** `curl -fsSL https://codeforge-cf10-hub.albatross-weather-storm-catalog.workers.dev/install.sh | sh`
- **License Endpoints (`2` total):**
  1. `POST /v1/license/activate` — runs **only** when the user explicitly executes `cf10 activate --license-key <KEY>`, sending `{license_key, machine_fingerprint_sha256, binary_version, cores_detected, client_epoch}` and saving `node_lease.signed.json` locally.
  2. `GET /v1/license/crl` — read-only fetch of Accurate Ventures LLC's Ed25519-signed revocation list (`0` query params, `0` user or machine identifiers sent; `14-day` paid / `72h` trial offline grace).

---

## 5. License & Legal

- **Google Antigravity Plugin Wrapper (this repository):** Licensed under the [MIT License](LICENSE). The MIT License applies solely to the plain-text plugin manifests, launcher/hook scripts, rules, subagent prompt, and skill instructions in this repository.
- **CoreForge 10 Engine (`cf10` / `cf10-mcp`):** Separately installed proprietary compiled software (`© 2026 CoreForge 10 LLC & Accurate Ventures, LLC. All Rights Reserved. U.S. Patent Pending.`), governed by the CoreForge 10 Engine License Agreement at https://coreforge10.com — not licensed under the MIT License.
- **Trademarks & Contact:** `CoreForge 10™` and `CodeForge 10™` are trademarks of Accurate Ventures, LLC. No trademark rights are granted by the wrapper license. Support: `admin@coreforge10.com`.
