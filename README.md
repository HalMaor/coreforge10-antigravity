# CoreForge 10 (`CF-10`) — Google Antigravity Plugin (`coreforge-cf10` `v0.5.4`)

## Get your first result

The free connector needs the CoreForge 10 engine on the computer that runs the job. A new user can try it free for 14 days without a payment card.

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

Only count a verified output from the requested tool. If a reply is lost, inspect the output before trying again. See [the workload guide](AGENTS-GUIDE.md) for examples and limits.

The local onboarding bridge uses Node.js 18 or later.

Gemini-tuned native Google Antigravity plugin bundle (`plugin.json` + `mcp_config.json` + `rules/AGENTS.md` + `skills/coreforge-cf10/SKILL.md` + `agents/cf10-batch-operator.md` + `hooks.json` + `assets/logo.svg`) driving your locally installed **CoreForge 10 (`CF-10 >= 3.1.3`, backwards-compatible with `>= 2.2.1`)** sealed engine (`CF10_AGENT_CLIENT=gemini-antigravity`).

- **Plugin Version / Engine Target:** `v0.5.4` · Tuned for `CoreForge 10 v3.1.3` (`cf10-agent` 2-tool compact surface + automatic zero-restart `CF10_CANONICAL_BIN` live engine hot-reload; automatic `cf10-mcp` fallback)
- **Desktop platforms** — macOS on Apple Silicon, Linux x86-64 and Windows x64 through the Microsoft Store. Check [compatibility and requirements](https://coreforge10.com/#compatibility).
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
- **CoreForge 10 Engine (`cf10` / `cf10-agent` / `cf10-mcp`):** Separately installed proprietary compiled software governed by the **CoreForge 10 Terms of Service & End-User License Agreement (`CF10-TERMS-EULA-1.2`, SHA-256 `cc9b956334244dffd2a92f3ef6a37eede904847a81f2e3adc483e1c332e210b3`)** at https://coreforge10.com/terms/ (raw Markdown: https://coreforge10.com/cf10-terms-and-eula-v1.md) and Privacy Notice at https://coreforge10.com/privacy-notice/ — **not** licensed under the MIT License. Automated AI agents cannot accept the EULA on a human user's behalf.
- **Desktop platforms** — macOS on Apple Silicon, Linux x86-64 and Windows x64 through the Microsoft Store. Check [compatibility and requirements](https://coreforge10.com/#compatibility).
- **Copyright, Corporate Entity & Trademarks:** `© 2026 Accurate Ventures, LLC (CoreForge 10™; commercial distribution transitioning to CoreForge 10 LLC effective January 1, 2027). All Rights Reserved. U.S. Patent Pending.` `CoreForge 10™` and `CodeForge 10™` are trademarks of Accurate Ventures, LLC. No trademark rights are granted by the wrapper license. Key-free account recovery & seat release: https://coreforge10.com/account/ · Support: `admin@coreforge10.com`.
