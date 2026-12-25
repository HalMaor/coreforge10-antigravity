#!/usr/bin/env python3
"""Antigravity-native non-blocking, debounced 6+ file-read reminder for CoreForge 10 v0.6.0-rc.1 (Desktop Compute).

- Never blocks, rewrites, or slows down 1-5 file reads, rg -n searches, or existing scripts.
- Only when >=6 separate read_file/view_file calls occur in a single turn with 0 CF-10 batch calls,
  injects ONE debounced PreInvocation systemMessage reminder for that turn, then stays silent.
- Always fails open (`{}` on stdout, exit 0) on any unexpected payload or I/O error.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import tempfile
from pathlib import Path
from typing import Any

THRESHOLD_READS = 6


def _state_path(payload: dict[str, Any]) -> Path:
    conv_id = str(payload.get("conversationId") or "default")
    conv_key = hashlib.sha256(conv_id.encode("utf-8")).hexdigest()[:16]
    art_dir = payload.get("artifactDirectoryPath")
    if isinstance(art_dir, str) and art_dir.strip():
        scratch = Path(art_dir) / "scratch"
        try:
            scratch.mkdir(parents=True, exist_ok=True)
            return scratch / f".cf10_hook_state_{conv_key}.json"
        except Exception:
            pass
    base = Path(os.environ.get("PLUGIN_DATA") or tempfile.gettempdir())
    base.mkdir(parents=True, exist_ok=True)
    return base / f".cf10_hook_state_{conv_key}.json"


def _load_state(path: Path) -> dict[str, Any]:
    if path.is_file():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"reads_in_turn": 0, "cf10_used_in_turn": False, "nudged_in_turn": False}


def _save_state(path: Path, state: dict[str, Any]) -> None:
    tmp = Path(str(path) + ".tmp")
    tmp.write_text(json.dumps(state), encoding="utf-8")
    tmp.replace(path)


def handle_post_tool(payload: dict[str, Any]) -> dict[str, Any]:
    sp = _state_path(payload)
    state = _load_state(sp)
    tc = payload.get("toolCall") or {}
    tname = str(tc.get("name") or "")
    targs = tc.get("args") or {}
    if tname in {"read_file", "view_file"}:
        state["reads_in_turn"] = int(state.get("reads_in_turn") or 0) + 1
    elif "cf10" in tname or (
        tname == "call_mcp_tool" and "cf10" in str(targs.get("ServerName") or "").lower()
    ):
        state["cf10_used_in_turn"] = True
    _save_state(sp, state)
    return {}


def handle_pre_invocation(payload: dict[str, Any]) -> dict[str, Any]:
    sp = _state_path(payload)
    inv_num = int(payload.get("invocationNum") or 0)
    if inv_num == 0:
        _save_state(sp, {"reads_in_turn": 0, "cf10_used_in_turn": False, "nudged_in_turn": False})
        return {}
    state = _load_state(sp)
    reads = int(state.get("reads_in_turn") or 0)
    if reads >= THRESHOLD_READS and not state.get("cf10_used_in_turn") and not state.get("nudged_in_turn"):
        state["nudged_in_turn"] = True
        _save_state(sp, state)
        return {
            "injectSteps": [
                {
                    "systemMessage": {
                        "systemMessage": (
                            "CoreForge 10 desktop compute reminder: 6+ separate file reads ran this turn. "
                            "Keep targeted known-file reads direct; for bulk spatial/vector joins (gpu_spatial_matrix), "
                            "10+ saved HTML/MD corpora (document_chunk_extract), 50MB+ or partitioned logs/CSV (large_file_reduce), "
                            "SQLite/D1 packs (d1_sql_pack), 50+ file multi-rule occurrence/AST scans (codebase_file_scan), "
                            "or supporting PDF/DOCX/XLSX/4+ image folders, consider cf10_multicore_batch "
                            "(or invoke_subagent cf10-batch-operator on flash)."
                        )
                    }
                }
            ]
        }
    return {}


def main() -> int:
    try:
        mode = sys.argv[1] if len(sys.argv) > 1 else ""
        raw = sys.stdin.read()
        payload = json.loads(raw) if raw.strip() else {}
        if mode == "post-tool":
            out = handle_post_tool(payload)
        elif mode == "pre-invocation":
            out = handle_pre_invocation(payload)
        else:
            out = {}
        sys.stdout.write(json.dumps(out) + "\n")
    except Exception:
        sys.stdout.write("{}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
