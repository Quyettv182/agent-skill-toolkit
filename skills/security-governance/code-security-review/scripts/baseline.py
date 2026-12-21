#!/usr/bin/env python3
"""Baseline sổ sách cho audit tăng dần (code-security-review).

Script của nhà, viết mới 2026-12-11 theo khái niệm baseline của
cloudflare/security-audit-skill (MIT) — không chép code upstream.
Python stdlib thuần, không mạng, không chạy code của repo đích.

Việc nó làm, và chỉ việc đó:
  create  : băm SHA-256 từng file trong phạm vi, ghi baseline.json
            kèm danh sách finding đã biết (nếu được cấp).
  check   : so cây file hiện tại với baseline, liệt kê file
            đã đổi / mới thêm / đã xoá, và finding đã biết nằm
            trong các file đó (để lượt rà sau không báo lại lỗi cũ).

Giới hạn: baseline là sổ sách, không phải phán quyết. File không đổi
không có nghĩa là an toàn; finding đã biết mà thay đổi làm nặng thêm
vẫn phải báo cáo lại. Reviewer quyết, script chỉ chỉ chỗ đã đổi.
"""

import argparse
import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "target"}


def hash_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def scan(root: Path, exclude: Path | None) -> dict[str, str]:
    files: dict[str, str] = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for name in sorted(filenames):
            p = Path(dirpath) / name
            if exclude is not None and p.resolve() == exclude:
                continue
            rel = p.relative_to(root).as_posix()
            if p.is_symlink():
                # Ghi đích của symlink, không đi theo — tránh đọc ngoài phạm vi.
                files[rel] = "symlink:" + os.readlink(p)
            else:
                files[rel] = hash_file(p)
    return files


def cmd_create(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"không phải thư mục: {root}", file=sys.stderr)
        return 2
    out = Path(args.out).resolve()
    findings = []
    if args.findings:
        findings = json.loads(Path(args.findings).read_text(encoding="utf-8"))
        if not isinstance(findings, list):
            print("--findings phải là một JSON list", file=sys.stderr)
            return 2
    baseline = {
        "version": 1,
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "root_name": root.name,
        "files": scan(root, exclude=out),
        "known_findings": findings,
    }
    out.write_text(json.dumps(baseline, ensure_ascii=False, indent=2) + "\n",
                   encoding="utf-8")
    print(f"baseline: {len(baseline['files'])} file, "
          f"{len(findings)} finding đã biết -> {out}")
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    baseline_path = Path(args.baseline).resolve()
    baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
    old: dict[str, str] = baseline.get("files", {})
    new = scan(root, exclude=baseline_path)
    changed = sorted(k for k in new if k in old and new[k] != old[k])
    added = sorted(k for k in new if k not in old)
    removed = sorted(k for k in old if k not in new)
    touched = set(changed) | set(added) | set(removed)
    known_here = [f for f in baseline.get("known_findings", [])
                  if isinstance(f, dict) and f.get("file") in touched]
    result = {
        "changed": changed,
        "added": added,
        "removed": removed,
        "unchanged_count": len(new) - len(changed) - len(added),
        "known_findings_in_touched_files": known_here,
    }
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for label, items in (("ĐÃ ĐỔI", changed), ("MỚI THÊM", added),
                             ("ĐÃ XOÁ", removed)):
            print(f"{label} ({len(items)}):")
            for item in items:
                print(f"  {item}")
        print(f"KHÔNG ĐỔI: {result['unchanged_count']} file")
        print(f"FINDING ĐÃ BIẾT trong file đã chạm ({len(known_here)}):")
        for f in known_here:
            print(f"  {f.get('id', '?')} — {f.get('file', '?')}"
                  f":{f.get('line', '?')} {f.get('issue_summary', '')}".rstrip())
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    p_create = sub.add_parser("create", help="tạo baseline.json")
    p_create.add_argument("root", help="thư mục gốc phạm vi rà")
    p_create.add_argument("--out", default="baseline.json")
    p_create.add_argument("--findings",
                          help="file JSON list finding đã biết (id, file, line, ...)")
    p_create.set_defaults(func=cmd_create)
    p_check = sub.add_parser("check", help="liệt kê file đã đổi so với baseline")
    p_check.add_argument("root", help="thư mục gốc phạm vi rà")
    p_check.add_argument("--baseline", default="baseline.json")
    p_check.add_argument("--json", action="store_true", help="in JSON thay vì text")
    p_check.set_defaults(func=cmd_check)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
