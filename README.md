# CoreForge 10 (`CF-10`) — Google Antigravity Plugin (`coreforge-cf10` `v0.6.0-rc.2`)

> **Multi-assistant workstations:** Use the dedicated sovereign plugin for each AI assistant on your computer via the [CoreForge 10 Umbrella Plugin Catalog](https://github.com/HalMaor/coreforge10-plugins). *(Desktop CoreForge 10 on macOS, Linux, and Windows is completely separate from the mobile iOS/Android scanner app `CoreForge 10 Light`.)*

## Get your first result

The free connector needs the CoreForge 10 desktop engine on the computer that runs the job. A new user can try it free for 14 days without a payment card.

**Using an assistant?** Once the connector is enabled, ask it this.

> Check `cf10_multicore_status` on this computer. If setup is needed, tell me what is missing and ask before installation. Let me handle the terms and any private key myself. Then check again and ask before running a temporary sample. Show me the measured result.

**Manual setup on Apple Silicon Mac or x86-64 Linux** — If the engine is missing, run this in your own terminal. It downloads and runs the official installer. Stop if it fails.

```sh
( umask 077; f=$(mktemp "${TMPDIR:-/tmp}/cf10-setup.XXXXXXXX") || exit 1; trap 'rm -f -- "$f"' 0; curl -q -fsSL --proto =https --proto-redir =https -o "$f" https://codeforge-cf10-hub.albatross-weather-storm-catalog.workers.dev/install.sh && test -s "$f" && sh "$f" )
```

After a successful install, use the setup window if it opened. Otherwise run `"$HOME/.local/bin/cf10" ui` on a desktop. For a new trial over SSH, run `"$HOME/.local/bin/cf10" trial` in your own interactive terminal. Already licensed? Skip the trial. [Recover access](https://coreforge10.com/account/) if needed. Never put a key in an assistant message.

**Windows 10/11 x64** — Install [CoreForge 10 from Microsoft Store](https://apps.microsoft.com/detail/9N8HXPTDFX46) or run `winget install 9N8HXPTDFX46 --source msstore`. Open **CoreForge 10** from Start, or run `cf10 ui` in a new local terminal. If the command is missing, check **App execution aliases** for `cf10.exe` before reinstalling. In Card 2, **Get 14-Day Trial Key** opens the website. Complete the form yourself. Return to Card 2, use your key privately and select **Activate Key**. Keep the screen private because the Store build may show the key while you type. Already have access? Use [account recovery](https://coreforge10.com/account/) if needed. Return to your editor and refresh status.

**Check real work** — After the status tool confirms access, try this on synthetic data in a fresh temporary folder.

> Use cf10_multicore_batch with large_file_reduce on 8,192 synthetic JSONL records, IDs 0 through 8,191. Give every record 640 padding characters. Set status to 503 for IDs divisible by 64 and 200 for the rest. Filter for 503 into a fresh temporary output file. Verify exactly 128 matching IDs, from 0 to 8,128 in steps of 64.

Only count a verified output from the requested tool. If a reply is lost, inspect the output before trying again. See [the desktop compute workload guide](AGENTS-GUIDE.md) for direct 1-step recipes and thresholds.

The local onboarding bridge uses Node.js 18 or later.

Gemini-tuned native Google Antigravity plugin bundle (`plugin.json` + `mcp_config.json` + `rules/AGENTS.md` + `skills/coreforge-cf10/SKILL.md` + `agents/cf10-batch-operator.md` + `hooks.json` + `assets/logo.svg`) driving your locally installed **CoreForge 10 (`CF-10 >= 3.1.6 / 3.2.0`, backwards-compatible with `>= 2.2.1`)** sealed desktop compute engine (`CF10_AGENT_CLIENT=gemini-antigravity`, `CF10_MCP_INSTRUCTIONS=short`).

- **Plugin Version / Engine Target:** `v0.6.0-rc.2` · Tuned for `CoreForge 10 v3.1.6 / v3.2.0` (`cf10-agent` 2-tool compact surface + embedded 1-step JSON call templates + Universal Proxy zero-email auto-trial activation + zero-restart `CF10_CANONICAL_BIN` live engine hot-reload + passive foreign-host mute)
- **Desktop platforms** — macOS on Apple Silicon, Linux x86-64 and Windows x64 through the Microsoft Store. Check [compatibility and requirements](https://coreforge10.com/#compatibility).
- **Contract:** `accurate-ventures.cf10-plugin-contract.v1`
- **Public Signed Claims Ledgers:**
  - `v3` Per-Lane Public Ledger (`CoreForge 10 v3.1.0` benchmark baseline, never averaged across platforms): https://coreforge10.com/cf10-claims.json (`coreforge10.claims.v3`, `"edition": "public"`, SHA-256 `87b6ef6a03f51c059490d0322423779a48a5354fc78c876b8479ac598acd18ba`)
  - `v2` Baseline Ledger (`CF-10 v2.2.1`): https://coreforge10.com/cf10-claims.v2.json (`coreforge10.claims.v2`, SHA-256 `6aac60fd6431df5105a237fe07ed6fd7e6b4af640fa646743452458e60d9cac2`)

---

## 1. Google Antigravity `v0.6.0` Desktop-Compute-First Architecture

1. **Desktop-Compute-First Routing (`<= 165`-Token `rules/AGENTS.md` + `CF10_MCP_INSTRUCTIONS=short`):** Prioritizes local hardware GPU & 3D-indexed spatial/vector matrix joins (`gpu_spatial_matrix`), `10+` saved HTML contact/lead ETL & Markdown RAG corpora (`document_chunk_extract`), `50 MB+` or partitioned multi-file log/NDJSON/CSV reduction (`large_file_reduce`, exact big-int/decimal group sums), CSV/JSON to SQLite & `< 100 KB` D1 SQL (`d1_sql_pack`), and `50+` file multi-rule regex occurrence / Python-AST / secret audits (`codebase_file_scan`) — while keeping `1–5` file edits, known-symbol `rg -n`, and quick `< 25 MB` shell scripts direct.
2. **Embedded 1-Step Tool Recipes & `cf10-batch-operator` Flash Subagent:** Embeds direct 1-line JSON templates inside `cf10_multicore_batch`'s tool description (eliminating exploratory `describe` round-trips) and delegates heavy multi-file sweeps to `cf10-batch-operator` (`flash`) so main `Neon` / `Carbon` / `Pro` context stays compact.
3. **Sovereign Host Isolation (`isForeignHost` Passive Zero-Tool Mute):** Installs exclusively into `~/.gemini/config/plugins/coreforge-cf10` and passively returns `{ tools: [] }` if imported by a non-Antigravity MCP host (`Claude`, `Codex`, `Grok`, `Cursor`, or `Gemini CLI`), preventing duplicate tool collisions on multi-agent workstations.
4. **Zero-Restart Live Engine Hot-Reload (`CF10_CANONICAL_BIN`):** Exports `CF10_CANONICAL_BIN="$HOME/.local/bin/cf10"` so installing or upgrading the local engine hot-reloads resident MCP sessions in-place on the next tool call without restarting Antigravity.

---

## 2. Connect the plugin

Install or update this Google Antigravity plugin wrapper:

```bash
# Preview planned changes without writing files
python3 scripts/install_antigravity_plugin.py --dry-run

# Install or update in ~/.gemini/config/plugins/coreforge-cf10/
python3 scripts/install_antigravity_plugin.py

# Verify installed plugin manifest, rule, skill, subagent, hook, and MCP config
python3 scripts/install_antigravity_plugin.py --check

# Uninstall only this plugin bundle (never touches config.json, sibling plugins, or user MCP servers)
# To remove later: python3 scripts/install_antigravity_plugin.py --uninstall
```

Manage or toggle the bundle in Antigravity Customizations (`customization://coreforge-cf10`). *(If upgrading a workstation that previously ran an earlier `cf10-multicore` local stub plugin, disable or uninstall `customization://cf10-multicore` so only `coreforge-cf10` is active.)*

---

## 3. Network & Data-Handling Disclosure

- **Privacy Notice:** https://coreforge10.com/privacy-notice/
- **Account Recovery, Seat Release & Key Rotation (No Key Needed):** https://coreforge10.com/account/
- **100% Local Engine Processing:** Zero source files, PDFs, scanned page images, Word/Excel cells, prompts, filenames, HTML pages, CSV/SQL rows, screenshots, OCR text, or local telemetry ever leave your machine during `cf10-agent`, `cf10-mcp`, or `cf10 run-batch` execution. *(Only compact results you choose to pass into an AI chat session are seen by your chosen AI model provider.)*
- The installer above downloads the signed engine separately.
- **License Endpoints (`2` total):**
  1. `POST /v1/license/activate` (and signed lease renewal) — binds `{license_key, machine_fingerprint_sha256, binary_version, cores_detected}` and saves `state/node_lease.signed.json` locally (`336`-hour 14-day evaluation lease from first activation).
  2. `GET /v1/license/crl` — read-only fetch of the Ed25519-signed revocation list (`0` query params, `0` user or machine identifiers sent).

---

## 4. License & Legal

- **Plugin / Extension Wrapper (this repository):** Licensed under the [MIT License](LICENSE). The MIT License applies **solely** to the plain-text plugin manifests, launcher/hook/installer scripts, rules, subagent/command definitions, and skill instructions in this repository (`0` compiled engine binaries or proprietary engine source included).
- **CoreForge 10 Engine (`cf10` / `cf10-agent` / `cf10-mcp`):** Separately installed proprietary compiled software governed by the **CoreForge 10 Terms of Service & End-User License Agreement (`CF10-TERMS-EULA-1.3` `Rev 3`, SHA-256 `4083c475376b1ea75894bb079a976debe7eabc68cfd74f032cbc7765d4415342`)** at https://coreforge10.com/terms/ and Privacy Notice at https://coreforge10.com/privacy-notice/ — **not** licensed under the MIT License. Downloading, installing, or invoking the Software via an installer or enabled AI connector activates the `$0.00` no-card 14-day Free Trial by proxy (`§2.1(b)`; opt out via `CF10_NO_AUTO_TRIAL=1` or `cf10 trial --revoke`); paid subscriptions (`§2.1(d)`) remain strictly direct human Billing-Owner only.
- **Desktop platforms** — macOS on Apple Silicon, Linux x86-64 and Windows x64 through the Microsoft Store. Check [compatibility and requirements](https://coreforge10.com/#compatibility).
- **Copyright, Corporate Entity & Trademarks:** `© 2026 Accurate Ventures, LLC (CoreForge 10™; commercial distribution transitioning to CoreForge 10 LLC effective January 1, 2027). All Rights Reserved. U.S. Patent Pending.` `CoreForge 10™` and `CodeForge 10™` are trademarks of Accurate Ventures, LLC. No trademark rights are granted by the wrapper license. Key-free account recovery & seat release: https://coreforge10.com/account/ · Support: `admin@coreforge10.com`.
