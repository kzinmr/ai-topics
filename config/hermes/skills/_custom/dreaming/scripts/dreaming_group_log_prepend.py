#!/usr/bin/env python3
"""Healthy-log prepend for dreaming-GROUP mode (no wiki content edits, only archive JSON + log entry).

Use this when log.md is HEALTHY (single `# Wiki Log` header at line 1). It does NOT repair
buried/duplicate headers — for that use the sibling repair_log_md_header.py (which deletes sibling
entries above a buried header and is destructive on a healthy log).

Guards encoded (SKILL.md pitfall 14b):
  - header count by LINE-START match, never substring .count()
  - assert exactly 1 header at L1, else ABORT (do not auto-repair)
  - anchor on italic description line + single \n (tolerates missing blank line)
  - NO global blank-line collapse
  - idempotency: skip if the marker line already present

Usage:
  python3 dreaming_group_log_prepend.py <log.md> <entry.md> <unique-marker>

  <entry.md> should START with a blank line then the `## [YYYY-MM-DD] ...` heading (write via
  write_file to keep CJK out of the shell). <unique-marker> is e.g.
  "## [2026-12-16] dreaming group | run 20261216T180014Z".
"""
import sys

def main():
    if len(sys.argv) != 4:
        print(__doc__)
        return 2
    log_path, entry_path, marker = sys.argv[1], sys.argv[2], sys.argv[3]

    with open(log_path) as f:
        txt = f.read()
    with open(entry_path) as f:
        entry = f.read().lstrip("\n")

    if marker in txt:
        print("already present, no-op:", marker)
        return 0

    lines = txt.split("\n")
    headers = [i for i, l in enumerate(lines) if l.strip() == "# Wiki Log"]
    print("header lines (1-based):", [h + 1 for h in headers])
    if len(headers) != 1 or headers[0] != 0:
        print("ABORT: log.md is not a single-header-at-L1 healthy log. "
              "Use repair_log_md_header.py instead (it handles burial, destructively).")
        return 3

    italic = "_Log of all wiki changes. Newest entries at top._"
    if italic not in txt:
        print("ABORT: italic description anchor missing — investigate before inserting.")
        return 4
    anchor = italic + "\n"

    new = txt.replace(anchor, anchor + "\n" + entry + "\n", 1)

    # re-assert integrity (line-start, not substring)
    n_headers = len([l for l in new.split("\n") if l.strip() == "# Wiki Log"])
    assert n_headers == 1, "header count drifted to %d" % n_headers
    assert new.count("\n \n") == txt.count("\n \n"), "stray whitespace-line introduced"

    with open(log_path, "w") as f:
        f.write(new)
    print("inserted after italic anchor:", marker)
    print("blank-paragraph delta:", new.count("\n\n") - txt.count("\n\n"),
          "(single-digit = healthy; dozens+ = over-collapse, revert)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
