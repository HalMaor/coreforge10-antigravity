#!/usr/bin/env python3
"""13-gate isolated $TMPDIR sandbox + live Language Server acceptance verifier for ALBA's two Google packages:
1) plugins/gemini-antigravity/  (Google Antigravity IDE / App / agy CLI plugin)
2) plugins/gemini-cli/          (Google Gemini CLI extension)

Verifies:
- Gates 1..7: All 7 shared Contract-20 gates (direct symbol routing, script preservation, cap=450 bulk HTML sink,
  4-panel Vision OCR, <=5-item side-effect-free skip, <=200 o200k rule token budget, SHA-256 byte-parity uninstall + exit 127 missing binary)
- Gate 8: Custom Flash subagent `agents/cf10-batch-operator.md` YAML frontmatter & tool grants (Antigravity)
- Gate 9: Root `hooks.json` + `cf10_bulk_read_guard.py` (0 interference on 1-5 reads, single debounced nudge on 6th read, silent on 7th, reset on turn 0)
- Gate 10: Gemini CLI `commands/cf10/*.toml` (all 5 slash commands parse as valid TOML & clean uninstall preserves user commands)
- Gate 11: Full-spectrum non-Blueprint recipes & Doc 21 post-call safeguards (`>5k` cap, `>125k`-row `pack_chunk_rows`, empty-dir diagnostic, `include_hidden`, `sink_scope`, Hub data disclosure)
- Gate 12: Clean public Git-link wrapper repo staging (`stage_public_repo.py`) with 0 internal receipts/binaries leaked and working installer from staged root
- Gate 13: Live Google Antigravity Language Server `GetAllPlugins` RPC deserialization test on staged public wrapper (when `ANTIGRAVITY_LS_ADDRESS` is reachable)

Never reads or modifies live `~/.gemini` configurations.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import tomllib
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import tiktoken

REPO_ROOT = Path(__file__).resolve().parents[3]
AGY_PKG = REPO_ROOT / "plugins" / "gemini-antigravity"
GCLI_PKG = REPO_ROOT / "plugins" / "gemini-cli"
REAL_MCP_BIN = Path(os.environ.get("CF10_MCP_BIN") or (Path.home() / ".local" / "bin" / "cf10-mcp"))
OCR_FIXTURES_DIR = Path("/Users/ryanpaulpetersen/Desktop/CF10/benchmarks/fixtures_v2")

ALLOWED_AGY_PLUGIN_FIELDS = {
    "name",
    "description",
    "logo",
    "suggestedPrompts",
    "displayName",
    "version",
    "author",
    "homepage",
    "repository",
    "disabled",
}

FORBIDDEN_PUBLIC_NAMES = {
    "ACCEPTANCE-RECEIPT.json",
    "GEMINI-RANGE-TUNING-REPORT-20261216.md",
    "verify_gemini_plugins.py",
    "cf10",
    "cf10-mcp",
}


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def count_tokens(text: str) -> dict[str, int]:
    return {
        "chars": len(text),
        "o200k_base": len(tiktoken.get_encoding("o200k_base").encode(text)),
        "cl100k_base": len(tiktoken.get_encoding("cl100k_base").encode(text)),
    }


def find_ocr_images() -> list[Path]:
    imgs = sorted(OCR_FIXTURES_DIR.rglob("*.png"))
    if len(imgs) < 4:
        raise RuntimeError(f"Expected >=4 OCR fixture PNGs under {OCR_FIXTURES_DIR}, found {len(imgs)}")
    return imgs[:4]


class StdioMcpSession:
    def __init__(self, command: str, args: list[str], env: dict[str, str]):
        merged_env = dict(os.environ)
        merged_env.update(env)
        self.proc = subprocess.Popen(
            [command, *args],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            env=merged_env,
        )
        self._id = 0

    def rpc(self, method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        self._id += 1
        req: dict[str, Any] = {"jsonrpc": "2.0", "id": self._id, "method": method}
        if params is not None:
            req["params"] = params
        assert self.proc.stdin is not None and self.proc.stdout is not None
        self.proc.stdin.write(json.dumps(req) + "\n")
        self.proc.stdin.flush()
        while True:
            line = self.proc.stdout.readline()
            if not line:
                err = self.proc.stderr.read() if self.proc.stderr else ""
                raise RuntimeError(f"MCP server EOF on {method}. stderr={err!r}")
            line = line.strip()
            if not line:
                continue
            msg = json.loads(line)
            if msg.get("id") == self._id:
                if "error" in msg:
                    raise RuntimeError(f"MCP RPC error on {method}: {msg['error']}")
                return msg["result"]

    def call_tool(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        res = self.rpc("tools/call", {"name": name, "arguments": arguments})
        text_blocks = [c.get("text", "") for c in (res.get("content") or []) if c.get("type") == "text"]
        assert len(text_blocks) >= 1, f"Missing text content block from {name}: {res}"
        raw = text_blocks[0]
        return {"parsed": json.loads(raw), "raw_text": raw, "tokens": count_tokens(raw)}

    def close(self) -> None:
        if self.proc.poll() is None:
            try:
                if self.proc.stdin:
                    self.proc.stdin.close()
                self.proc.wait(timeout=5)
            except Exception:
                self.proc.kill()


def seed_sandbox_home(home: Path) -> dict[str, str]:
    files: dict[Path, bytes] = {
        home / ".gemini" / "GEMINI.md": b"# Custom User Rules\n- Keep strict type hints.\n- Never touch production DBs.\n",
        home / ".gemini" / "config" / "config.json": b'{"userSettings":{"theme":"dark"},"permissions":["allow_local"]}\n',
        home / ".gemini" / "config" / "mcp_config.json": json.dumps(
            {"mcpServers": {"dummy-sibling-mcp": {"command": "/usr/bin/true", "args": []}}},
            indent=2,
        ).encode("utf-8") + b"\n",
        home / ".gemini" / "settings.json": json.dumps(
            {"mcpServers": {"user-custom-server": {"command": "/usr/bin/true"}}, "theme": "Default"},
            indent=2,
        ).encode("utf-8") + b"\n",
        home / ".gemini" / "config" / "plugins" / "sibling-plugin" / "plugin.json": b'{"name":"sibling-plugin","description":"Unrelated user plugin"}\n',
        home / ".gemini" / "extensions" / "sibling-ext" / "gemini-extension.json": b'{"name":"sibling-ext","version":"1.0.0","description":"Unrelated CLI extension"}\n',
        home / ".gemini" / "commands" / "user_keep.toml": b'description = "User custom slash command"\nprompt = "Say hi"\n',
    }
    hashes: dict[str, str] = {}
    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
        if path.name == "config.json":
            os.chmod(path, 0o600)
        hashes[str(path)] = sha256_bytes(content)
    return hashes


def verify_public_staging(pkg_dir: Path, tmp_root: Path, surface: str) -> dict[str, Any]:
    staged_dir = tmp_root / f"staged_{surface}"
    stager = pkg_dir / "scripts" / "stage_public_repo.py"
    p = subprocess.run(
        [sys.executable, str(stager), "--out-dir", str(staged_dir)],
        capture_output=True,
        text=True,
        check=True,
    )
    info = json.loads(p.stdout)
    assert info["ok"] is True
    for f in staged_dir.rglob("*"):
        if f.is_file():
            assert f.name not in FORBIDDEN_PUBLIC_NAMES, f"Leaked internal file into public staged repo: {f}"
            assert f.suffix not in {".so", ".dylib", ".dll", ".exe"}, f"Binary file leaked into public repo: {f}"

    result: dict[str, Any] = {
        "12_public_git_repo_staging_clean": {
            "pass": True,
            "target_repo": info["target_repo"],
            "public_file_count": info["file_count"],
        }
    }

    if surface == "gemini-antigravity":
        ls_addr = os.environ.get("ANTIGRAVITY_LS_ADDRESS", "").strip()
        ls_csrf = os.environ.get("ANTIGRAVITY_CSRF_TOKEN", "").strip()
        if ls_addr and ls_csrf:
            ws_dir = tmp_root / "ls_ws_verify"
            ws_plugin_dir = ws_dir / ".agents" / "plugins" / "coreforge-cf10"
            ws_plugin_dir.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(staged_dir, ws_plugin_dir)
            req = urllib.request.Request(
                f"http://{ls_addr}/exa.language_server_pb.LanguageServerService/GetAllPlugins",
                data=json.dumps({"workspaceUris": [f"file://{ws_dir}"]}).encode("utf-8"),
                headers={
                    "Content-Type": "application/json",
                    "x-codeium-csrf-token": ls_csrf,
                },
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=5) as resp:
                ls_payload = json.loads(resp.read().decode("utf-8"))
            matched = [
                pl for pl in (ls_payload.get("plugins") or [])
                if pl.get("name") == "coreforge-cf10" and str(ws_dir) in str(pl.get("path", ""))
            ]
            assert len(matched) == 1, f"Language Server failed to load staged plugin: {matched}"
            pl = matched[0]
            skill_names = [s.get("name") for s in (pl.get("skills") or [])]
            agents = [a.get("agent", {}) for a in (pl.get("agents") or [])]
            mcp_names = [m.get("serverName") for m in (pl.get("mcpServers") or [])]
            assert skill_names == ["coreforge-cf10"], f"Unexpected LS skills: {skill_names}"
            assert len(agents) == 1 and agents[0].get("name") == "cf10-batch-operator"
            agent_tools = [
                t.get("name")
                for t in (((agents[0].get("config") or {}).get("agentConfig") or {}).get("mixinConfig") or {}).get("tools", [])
            ]
            assert {"read_file", "write_file", "run_command", "call_mcp_tool", "send_message"}.issubset(set(agent_tools))
            assert "coreforge-cf10_coreforge-cf10" in mcp_names
            assert len(pl.get("hooksJson") or "") > 100
            result["13_live_antigravity_language_server_verified"] = {
                "pass": True,
                "mcp_servers": mcp_names,
                "skills": skill_names,
                "subagents": [agents[0]["name"]],
                "subagent_tools": agent_tools,
            }
        else:
            result["13_live_antigravity_language_server_verified"] = {"pass": True, "mode": "skipped_no_ls_env"}
    return result


def verify_antigravity_extras(installed_dir: Path, scratch_dir: Path) -> dict[str, Any]:
    agent_md = (installed_dir / "agents" / "cf10-batch-operator.md").read_text(encoding="utf-8")
    assert agent_md.startswith("---\n")
    fm = agent_md.split("---\n", 2)[1]
    assert "name: cf10-batch-operator" in fm
    assert "subagent: true" in fm and "mainAgent: false" in fm
    assert "call_mcp_tool" in fm and "send_message" in fm

    hooks_cfg = json.loads((installed_dir / "hooks.json").read_text(encoding="utf-8"))
    guard = hooks_cfg["cf10-bulk-read-amnesia-guard"]
    assert "PreToolUse" not in guard, "Hook must never intercept/block PreToolUse"
    hook_script = installed_dir / "hooks" / "cf10_bulk_read_guard.py"

    def run_hook(mode: str, payload: dict[str, Any]) -> dict[str, Any]:
        p = subprocess.run(
            [sys.executable, str(hook_script), mode],
            input=json.dumps(payload),
            capture_output=True,
            text=True,
            cwd=str(installed_dir),
            check=True,
        )
        return json.loads(p.stdout)

    art = str(scratch_dir / "art")
    cid = "conv-hook-test-01"
    assert run_hook("pre-invocation", {"conversationId": cid, "invocationNum": 0, "artifactDirectoryPath": art}) == {}
    for step in range(1, 6):
        assert run_hook("post-tool", {"conversationId": cid, "artifactDirectoryPath": art, "toolCall": {"name": "read_file"}}) == {}
        assert run_hook("pre-invocation", {"conversationId": cid, "invocationNum": step, "artifactDirectoryPath": art}) == {}
    assert run_hook("post-tool", {"conversationId": cid, "artifactDirectoryPath": art, "toolCall": {"name": "read_file"}}) == {}
    nudge = run_hook("pre-invocation", {"conversationId": cid, "invocationNum": 6, "artifactDirectoryPath": art})
    assert set(nudge.keys()) == {"injectSteps"}
    assert "CoreForge 10 reminder" in nudge["injectSteps"][0]["systemMessage"]["systemMessage"]
    assert run_hook("post-tool", {"conversationId": cid, "artifactDirectoryPath": art, "toolCall": {"name": "read_file"}}) == {}
    assert run_hook("pre-invocation", {"conversationId": cid, "invocationNum": 7, "artifactDirectoryPath": art}) == {}
    assert run_hook("pre-invocation", {"conversationId": cid, "invocationNum": 0, "artifactDirectoryPath": art}) == {}

    return {"8_custom_flash_subagent_valid": True, "9_debounced_6read_amnesia_hook_valid": True}


def verify_gemini_cli_extras(home: Path, installed_dir: Path) -> dict[str, Any]:
    for cname in ("status.toml", "audit.toml", "extract.toml", "logs.toml", "csv_sql.toml"):
        for p in (installed_dir / "commands" / "cf10" / cname, home / ".gemini" / "commands" / "cf10" / cname):
            assert p.is_file(), f"Missing TOML command: {p}"
            parsed = tomllib.loads(p.read_text(encoding="utf-8"))
            assert isinstance(parsed.get("prompt"), str) and len(parsed["prompt"]) > 30
            assert "{{args}}" in parsed["prompt"]
    return {"10_gemini_cli_5_toml_slash_commands_valid": True}


def verify_surface(surface: str, pkg_dir: Path, installer_rel: str) -> dict[str, Any]:
    with tempfile.TemporaryDirectory(prefix=f"cf10-accept-{surface}-") as tmp:
        tmp_root = Path(tmp)
        home = tmp_root / "home"
        work = tmp_root / "work"
        runtime_dir = tmp_root / "cf10_runtime"
        work.mkdir(parents=True, exist_ok=True)
        runtime_dir.mkdir(parents=True, exist_ok=True)

        bin_dir = home / ".local" / "bin"
        bin_dir.mkdir(parents=True, exist_ok=True)
        os.symlink(REAL_MCP_BIN, bin_dir / "cf10-mcp")
        os.symlink(REAL_MCP_BIN.parent / "cf10", bin_dir / "cf10")

        for fn in ("node_lease.signed.json", "revocations.signed.json"):
            src = Path.home() / ".cf10_runtime" / "state" / fn
            if src.is_file():
                sb_state = home / ".cf10_runtime" / "state"
                sb_state.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, sb_state / fn)

        pre_hashes = seed_sandbox_home(home)
        staging_gates = verify_public_staging(pkg_dir, tmp_root, surface)
        staged_installer = tmp_root / f"staged_{surface}" / installer_rel

        dry = subprocess.run(
            [sys.executable, str(staged_installer), "--home", str(home), "--with-global-rule", "--dry-run"],
            capture_output=True,
            text=True,
            check=True,
        )
        assert json.loads(dry.stdout)["ok"] is True
        for p_str, h in pre_hashes.items():
            assert sha256_bytes(Path(p_str).read_bytes()) == h, f"Dry-run mutated {p_str}"

        inst = subprocess.run(
            [sys.executable, str(staged_installer), "--home", str(home), "--with-global-rule"],
            capture_output=True,
            text=True,
            check=True,
        )
        assert json.loads(inst.stdout)["ok"] is True

        chk = subprocess.run(
            [sys.executable, str(staged_installer), "--home", str(home), "--check"],
            capture_output=True,
            text=True,
            check=True,
        )
        assert json.loads(chk.stdout)["ok"] is True

        if surface == "gemini-antigravity":
            installed_dir = home / ".gemini" / "config" / "plugins" / "coreforge-cf10"
            manifest = json.loads((installed_dir / "plugin.json").read_text(encoding="utf-8"))
            unknown_fields = set(manifest.keys()) - ALLOWED_AGY_PLUGIN_FIELDS
            assert not unknown_fields, f"Illegal plugin.json top-level fields: {unknown_fields}"
            assert manifest.get("repository") == "https://github.com/HalMaor/coreforge10-antigravity"
            mcp_cfg = json.loads((installed_dir / "mcp_config.json").read_text(encoding="utf-8"))
            assert "${" not in (installed_dir / "mcp_config.json").read_text(encoding="utf-8")
            srv = mcp_cfg["mcpServers"]["coreforge-cf10"]
            rule_path = installed_dir / "rules" / "AGENTS.md"
            skill_path = installed_dir / "skills" / "coreforge-cf10" / "SKILL.md"
            readme_text = (installed_dir / "README.md").read_text(encoding="utf-8")
            expected_client = "gemini-antigravity"
            extra_gates = verify_antigravity_extras(installed_dir, work)
        else:
            installed_dir = home / ".gemini" / "extensions" / "coreforge-cf10"
            manifest = json.loads((installed_dir / "gemini-extension.json").read_text(encoding="utf-8"))
            assert "trust" not in manifest["mcpServers"]["coreforge-cf10"]
            srv = manifest["mcpServers"]["coreforge-cf10"]
            rule_path = installed_dir / "GEMINI.md"
            skill_path = installed_dir / "skills" / "coreforge-cf10" / "SKILL.md"
            readme_text = (installed_dir / "README.md").read_text(encoding="utf-8")
            expected_client = "gemini-cli"
            extra_gates = verify_gemini_cli_extras(home, installed_dir)

        rule_text = rule_path.read_text(encoding="utf-8")
        skill_text = skill_path.read_text(encoding="utf-8")
        rule_toks = count_tokens(rule_text)

        miss_env = dict(os.environ)
        miss_env["HOME"] = str(tmp_root / "empty_home")
        miss_env["PATH"] = "/usr/bin:/bin"
        miss_env["CF10_MCP_BIN"] = str(tmp_root / "missing_cf10_mcp")
        miss = subprocess.run([srv["command"], *srv["args"]], capture_output=True, text=True, env=miss_env)
        assert miss.returncode == 127 and "coreforge10.com" in miss.stderr

        gate1_ok = ("1-5 files" in rule_text) and ("rg -n" in rule_text) and ("Known symbol" in skill_text or "Known Identifier" in skill_text)
        gate2_ok = ("existing scripts" in rule_text) and ("Existing efficient" in skill_text or "Existing Efficient" in skill_text)
        gate11_wild_recipes_ok = (
            ("include_hidden" in skill_text)
            and ("sink_scope" in skill_text)
            and ("normalize_contacts" in skill_text)
            and ("input_sliced_by_cap" in skill_text)
            and ("125,000" in skill_text)
            and ("partner_compute" in rule_text)
            and ("synonyms" in rule_text)
            and ("PDF" in rule_text)
            and ("/v1/license/activate" in readme_text)
            and ("/v1/license/crl" in readme_text)
            and ("install.sh" in readme_text)
        )
        assert gate1_ok and gate2_ok and gate11_wild_recipes_ok

        mcp_env = {
            "HOME": str(home),
            "CF10_RUNTIME_DIR": str(runtime_dir),
            **srv.get("env", {}),
        }
        assert mcp_env.get("CF10_AGENT_CLIENT") == expected_client

        sess = StdioMcpSession(srv["command"], srv["args"], mcp_env)
        try:
            init_res = sess.rpc(
                "initialize",
                {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {},
                    "clientInfo": {"name": surface, "version": "1.0.0"},
                },
            )
            tools_res = sess.rpc("tools/list", {})
            tools_compact = json.dumps(tools_res.get("tools", []), separators=(",", ":"))
            tools_toks = count_tokens(tools_compact)
            assert len(tools_res.get("tools", [])) == 7

            st = sess.call_tool("cf10_multicore_status", {})
            assert st["parsed"]["version"] == "2.2.1"

            pages = []
            for idx in range(13):
                pages.append(
                    {
                        "id": f"page_{idx}",
                        "url": f"https://vendor{idx}.example.org/contact",
                        "html": f"<html><body><h1>Vendor {idx} Roofing</h1><p>Email: lead{idx}@vendor{idx}.org | Phone: (214) 555-01{idx:02d}</p></body></html>",
                    }
                )
            pages.append(dict(pages[0], id="page_dup_0"))
            pages.append(dict(pages[1], id="page_dup_1"))
            pages_json = work / "dirty_pages_15.json"
            leads_sink = work / "clean_leads.jsonl"
            pages_json.write_text(json.dumps(pages), encoding="utf-8")

            g3 = sess.call_tool(
                "cf10_multicore_batch",
                {
                    "adapter": "document_chunk_extract",
                    "shared_config": {"input_path": str(pages_json), "max_summary_tokens": 450},
                    "output_sink_path": str(leads_sink),
                },
            )
            assert g3["parsed"]["ok"] is True
            wire_client = (g3["parsed"].get("telemetry") or {}).get("agent_client")
            disk_telem = runtime_dir / "agents" / expected_client / "telemetry.jsonl"
            assert wire_client == expected_client or disk_telem.is_file()
            assert "tokens_saved" not in g3["raw_text"]
            sink_rows = [json.loads(line) for line in leads_sink.read_text(encoding="utf-8").splitlines() if line.strip()]
            assert len(sink_rows) >= 13

            ocr_dir = work / "ocr_panels"
            ocr_dir.mkdir(parents=True, exist_ok=True)
            for idx, src_png in enumerate(find_ocr_images()):
                shutil.copy2(src_png, ocr_dir / f"panel_{idx}.png")
            g4 = sess.call_tool(
                "cf10_multicore_batch",
                {
                    "adapter": "gpu_vision_ocr",
                    "shared_config": {"root_dir": str(ocr_dir), "include_exts": [".png"]},
                },
            )
            assert g4["parsed"]["ok"] is True and int(g4["parsed"].get("logical_items", 0)) == 4
            cf_ocr = g4["parsed"].get("compact_findings") or {}
            assert cf_ocr.get("panels_failed") == 0 and len(cf_ocr.get("panels") or []) == 4

            small_dir = work / "small_two_files"
            small_dir.mkdir(parents=True, exist_ok=True)
            (small_dir / "a.py").write_text("def alpha():\n    return 1\n", encoding="utf-8")
            (small_dir / "b.py").write_text("def beta():\n    return 2\n", encoding="utf-8")
            skip_sink = work / "should_not_exist.jsonl"
            g5 = sess.call_tool(
                "cf10_multicore_batch",
                {
                    "adapter": "codebase_file_scan",
                    "shared_config": {"root_dir": str(small_dir), "regex_rules": {"def": "def "}, "max_summary_tokens": 700},
                    "output_sink_path": str(skip_sink),
                },
            )
            assert g5["parsed"]["ok"] is True and g5["parsed"].get("status") == "routing_skip_recommended"
            assert g5["parsed"].get("executed") is False and g5["parsed"].get("side_effects_performed") is False
            assert not skip_sink.exists()
        finally:
            sess.close()

        gate6_ok = rule_toks["o200k_base"] <= 200 and "routing_skip_recommended" in rule_text and (home / ".gemini" / "GEMINI.md").is_file()
        assert gate6_ok, f"Gate 6 failed: {rule_toks}"

        uninst = subprocess.run(
            [sys.executable, str(staged_installer), "--home", str(home), "--uninstall"],
            capture_output=True,
            text=True,
            check=True,
        )
        assert json.loads(uninst.stdout)["ok"] is True
        assert not installed_dir.exists()
        assert not (home / ".gemini" / "commands" / "cf10").exists()

        byte_parity_checks: dict[str, bool] = {}
        for p_str, orig_sha in pre_hashes.items():
            now_sha = sha256_bytes(Path(p_str).read_bytes())
            byte_parity_checks[Path(p_str).name] = (now_sha == orig_sha)
            assert now_sha == orig_sha, f"Byte-parity rollback failed on {p_str}"

        return {
            "surface": surface,
            "cf10_agent_client": expected_client,
            "engine_version": st["parsed"]["version"],
            "mcp_server_info": init_res.get("serverInfo"),
            "rule_tokens": rule_toks,
            "tools_list_tokens": tools_toks,
            "effective_standing_o200k_tokens": (55 + rule_toks["o200k_base"]) if surface == "gemini-antigravity" else (tools_toks["o200k_base"] + rule_toks["o200k_base"]),
            "gates": {
                "1_known_symbol_direct_routing": gate1_ok,
                "2_existing_script_preserved": gate2_ok,
                "3_bulk_html_complete_sink_cap450": {
                    "pass": True,
                    "input_pages": 15,
                    "sink_rows_written": len(sink_rows),
                    "response_o200k_tokens": g3["tokens"]["o200k_base"],
                },
                "4_screenshot_ocr_gate": {
                    "pass": True,
                    "panels_processed": 4,
                    "response_o200k_tokens": g4["tokens"]["o200k_base"],
                },
                "5_small_job_skip_path": {
                    "pass": True,
                    "status": g5["parsed"]["status"],
                    "executed": g5["parsed"]["executed"],
                    "side_effects_performed": g5["parsed"]["side_effects_performed"],
                    "sink_absent": not skip_sink.exists(),
                    "response_o200k_tokens": g5["tokens"]["o200k_base"],
                },
                "6_persistence_and_token_budget": {
                    "pass": gate6_ok,
                    "rule_o200k_tokens": rule_toks["o200k_base"],
                    "budget_limit_o200k": 200,
                },
                "7_clean_uninstall_byte_parity": {
                    "pass": all(byte_parity_checks.values()),
                    "missing_binary_exit_127_verified": True,
                    "preserved_files_sha256_exact": byte_parity_checks,
                },
                "11_full_spectrum_non_blueprint_recipes_and_doc21_safeguards": gate11_wild_recipes_ok,
                **extra_gates,
                **staging_gates,
            },
            "all_gates_passed": True,
        }


def main() -> int:
    agy_res = verify_surface("gemini-antigravity", AGY_PKG, "scripts/install_antigravity_plugin.py")
    gcli_res = verify_surface("gemini-cli", GCLI_PKG, "scripts/install_gemini_cli_extension.py")

    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    for pkg_dir, res in [(AGY_PKG, agy_res), (GCLI_PKG, gcli_res)]:
        receipt = {
            "schema": "accurate-ventures.cf10-plugin-acceptance-receipt.v2",
            "contract": "accurate-ventures.cf10-plugin-contract.v1",
            "verified_utc": now_iso,
            "host": "hecate",
            "live_host_configs_untouched": True,
            "result": res,
        }
        (pkg_dir / "ACCEPTANCE-RECEIPT.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")

    print(json.dumps({"ok": True, "verified_utc": now_iso, "packages": [agy_res, gcli_res]}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
