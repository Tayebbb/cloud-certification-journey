#!/usr/bin/env python3
"""Pre-publish privacy, secret, and Jekyll front-matter check."""
import pathlib
import re
import sys

root = pathlib.Path(".")
forbidden_files = ["01-Profile.md", "05-Voucher.md"]
for fn in forbidden_files:
    if list(root.rglob(fn)):
        print(f"ERROR: Forbidden private file found: {fn}")
        sys.exit(1)

secret_re = re.compile(
    r"(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AIza[0-9A-Za-z_-]{35}|AKIA[0-9A-Z]{16}|-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----)"
)

for p in root.rglob("*"):
    if not p.is_file() or ".git" in p.parts or p.as_posix().startswith(".github/"):
        continue
    try:
        txt = p.read_text(encoding="utf-8")
    except Exception:
        continue
    if secret_re.search(txt):
        print(f"ERROR: Potential secret detected in {p}")
        sys.exit(1)

for p in (root / "docs").rglob("*.md"):
    txt = p.read_text(encoding="utf-8")
    if not txt.startswith("---\n"):
        print(f"ERROR: Missing YAML front matter in {p}")
        sys.exit(1)
    end = txt.find("\n---\n", 4)
    if end == -1:
        print(f"ERROR: Unterminated YAML front matter in {p}")
        sys.exit(1)
    fm = txt[4:end]
    if "docs/daily/" in p.as_posix() and p.name != "index.md":
        for field in ("title", "date", "kind"):
            found = False
            for line in fm.splitlines():
                if line.startswith(field + ":") and line[len(field) + 1:].strip():
                    found = True
            if not found:
                print(f"ERROR: Daily note missing '{field}' in {p}")
                sys.exit(1)

print("All privacy, secret, and front matter checks passed.")
