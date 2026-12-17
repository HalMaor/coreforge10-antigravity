#!/usr/bin/env python3
"""Stage the lean public Git-linked wrapper repository directory for HalMaor/coreforge10-antigravity.

Copies ONLY the open plain-text plugin wrapper files (zero internal tuning receipts,
zero engine source, zero compiled binaries) into `--out-dir` so the directory is ready
for instant `agy plugin install https://github.com/HalMaor/coreforge10-antigravity`
and Google Antigravity Partner Marketplace intake.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parent.parent
PUBLIC_FILES = (
    "plugin.json",
    "README.md",
    "mcp_config.json",
    "hooks.json",
    "hooks/cf10_bulk_read_guard.py",
    "assets/logo.svg",
    "agents/cf10-batch-operator.md",
    "rules/AGENTS.md",
    "skills/coreforge-cf10/SKILL.md",
    "scripts/install_antigravity_plugin.py",
)
OPTIONAL_PUBLIC_FILES = ("LICENSE",)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def stage(out_dir: Path) -> dict[str, object]:
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    copied: list[dict[str, object]] = []
    for rel in (*PUBLIC_FILES, *(r for r in OPTIONAL_PUBLIC_FILES if (PACKAGE_ROOT / r).is_file())):
        src = PACKAGE_ROOT / rel
        if not src.is_file():
            raise FileNotFoundError(f"Missing required public wrapper file: {src}")
        dst = out_dir / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        copied.append({"path": rel, "bytes": dst.stat().st_size, "sha256": sha256_file(dst)})

    return {
        "ok": True,
        "target_repo": "HalMaor/coreforge10-antigravity",
        "out_dir": str(out_dir),
        "file_count": len(copied),
        "license_present": (out_dir / "LICENSE").is_file(),
        "files": copied,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Stage lean public repo for HalMaor/coreforge10-antigravity")
    ap.add_argument(
        "--out-dir",
        default=str(PACKAGE_ROOT / "dist" / "coreforge10-antigravity"),
        help="Destination directory for the staged public GitHub repository root",
    )
    args = ap.parse_args(argv)
    res = stage(Path(args.out_dir).expanduser().resolve())
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
