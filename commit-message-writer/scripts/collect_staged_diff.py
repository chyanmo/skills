#!/usr/bin/env python3
"""Collect staged Git context for commit-message drafting."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def run_git(args: list[str], cwd: Path) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=str(cwd),
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if result.returncode != 0:
        message = result.stderr.strip() or result.stdout.strip() or "git command failed"
        raise RuntimeError(f"git {' '.join(args)}: {message}")
    return result.stdout.rstrip()


def main() -> int:
    cwd = Path.cwd()

    try:
        repo_root = Path(run_git(["rev-parse", "--show-toplevel"], cwd))
    except RuntimeError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1

    try:
        status = run_git(["status", "--short"], repo_root)
        staged_names = run_git(["diff", "--staged", "--name-only"], repo_root)
        staged_stat = run_git(["diff", "--staged", "--stat"], repo_root)
        staged_patch = run_git(["diff", "--staged"], repo_root)
    except RuntimeError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1

    if not staged_names.strip():
        print("[ERROR] No staged changes found.", file=sys.stderr)
        return 2

    print(f"# repo\n{repo_root}\n")
    print("# git status --short")
    print(status or "(empty)")
    print()
    print("# git diff --staged --name-only")
    print(staged_names)
    print()
    print("# git diff --staged --stat")
    print(staged_stat or "(empty)")
    print()
    print("# git diff --staged")
    print(staged_patch or "(empty)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
