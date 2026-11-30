#!/usr/bin/env python3
"""Carry source edits into the frozen markdown in _freeze, without rendering.

With `freeze: true`, CI renders knitr pages (dec, dec/date, dec/time, ...)
from the markdown stored in _freeze/<page>/execute-results/<format>.json,
so edits to a page's .qmd, or to any file it includes, never reach the site
until someone renders locally. Cloud sessions have no Quarto or R, so they
run this instead.

For each frozen page, the base is the last commit that touched its JSON.
The script diffs every source of the page (the .qmd plus its includes,
recursively) between that commit and the working tree, and applies each
changed block of lines to the frozen markdown, where the old block must
occur exactly once (widened with unchanged neighboring lines if needed).
It then sets "hash" to the md5 of the page's current .qmd, as Quarto does.

A block that can't be placed (it's in a code chunk whose output changed,
or it's ambiguous) is reported, and the script exits 1. Those pages need a
local render; the blocks that did apply are still written.

Usage: python3 .github/scripts/sync_freeze.py [--check]
  --check  report what would change without writing anything
"""
import difflib
import glob
import hashlib
import json
import os
import re
import subprocess
import sys

ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"],
                      capture_output=True, text=True, check=True).stdout.strip()
INCLUDE = re.compile(r"\{\{<\s*include\s+(\S+?)\s*>\}\}")


def git(*args):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def resolve(path, including_file):
    if path.startswith("/"):
        return os.path.normpath(path.lstrip("/"))
    return os.path.normpath(os.path.join(os.path.dirname(including_file), path))


def sources(page):
    """The page and every file it includes, recursively (repo-relative)."""
    seen, todo = [], [page]
    while todo:
        f = todo.pop()
        if f in seen or not os.path.exists(os.path.join(ROOT, f)):
            continue
        seen.append(f)
        with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
            todo += [resolve(p, f) for p in INCLUDE.findall(fh.read())]
    return seen


def place(md, old, new):
    """Replace the unique occurrence of old with new in md, or return None."""
    if old and md.count(old) == 1:
        return md.replace(old, new)
    return None


def apply_file(md, old_lines, new_lines):
    """Apply one source file's diff to md. Returns (md, failed_blocks)."""
    failed = []
    sm = difflib.SequenceMatcher(None, old_lines, new_lines, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        for k in range(0 if i1 < i2 else 1, 4):
            a, b = max(i1 - k, 0), min(i2 + k, len(old_lines))
            old = "\n".join(old_lines[a:b])
            new = "\n".join(old_lines[a:i1] + new_lines[j1:j2] + old_lines[i2:b])
            if not old.strip():
                continue
            out = place(md, old, new)
            if out is not None:
                md = out
                break
            if new.strip() and md.count(new) == 1 and md.count(old) == 0:
                break  # already applied
        else:
            failed.append("\n".join(old_lines[i1:i2] or new_lines[j1:j2])[:160])
    return md, failed


def main():
    check = "--check" in sys.argv
    ok = True
    for jf in sorted(glob.glob(os.path.join(ROOT, "_freeze/**/execute-results/*.json"),
                               recursive=True)):
        rel = os.path.relpath(jf, ROOT)
        page = os.path.dirname(os.path.dirname(rel))[len("_freeze/"):] + ".qmd"
        if not os.path.exists(os.path.join(ROOT, page)):
            continue
        base = (git("log", "-1", "--format=%H", "--", rel) or "").strip()
        if not base:
            continue
        with open(jf, encoding="utf-8") as fh:
            data = json.load(fh)
        md = data["result"]["markdown"]
        changed, failed = [], []
        for src in sources(page):
            old = git("show", f"{base}:{src}")
            with open(os.path.join(ROOT, src), encoding="utf-8") as fh:
                new = fh.read()
            if old is None or old == new:
                continue
            md, bad = apply_file(md, old.split("\n"), new.split("\n"))
            changed.append(src)
            failed += [f"{src}: {b}" for b in bad]
        if not changed:
            continue
        with open(os.path.join(ROOT, page), "rb") as fh:
            digest = hashlib.md5(fh.read()).hexdigest()
        print(f"{rel}: {', '.join(changed)}")
        for f in failed:
            print(f"  NOT APPLIED (render locally): {f!r}")
        ok = ok and not failed
        if not check and (md != data["result"]["markdown"] or data["hash"] != digest):
            data["result"]["markdown"] = md
            data["hash"] = digest
            with open(jf, "w", encoding="utf-8") as fh:
                fh.write(json.dumps(data, indent=2, ensure_ascii=False))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
