#!/usr/bin/env python3
"""Fail a pull request that changes visible files but has no screenshots.

Usage: pr_screenshots_check.py --body-file BODY --files-file FILES [--patterns P]

BODY is the pull request body. FILES lists changed paths, one per line.
PATTERNS is a comma-separated list. "*.html" matches a file name by glob;
"templates/" matches any path that has a directory named templates.
Exit 0 = pass, 1 = fail, 2 = bad usage.
"""
import argparse
import fnmatch
import re
import sys

DEFAULT_PATTERNS = "*.html,*.css,*.tmpl,templates/,static/,*.tsx,*.jsx"

_COMMENT = re.compile(r"<!--.*?-->", re.S)
_HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
_IMAGE = re.compile(r"!\[[^\]]*\]\([^)\s]+[^)]*\)|<img\s[^>]*src=", re.I)
_NO_CHANGE = re.compile(r"^\s*(?:[-*]\s+)?No visible change:\s*(\S.*)$", re.I)


def visible_files(files, patterns):
    """Return the changed files that match a visible-file pattern."""
    pats = [p.strip() for p in patterns.split(",") if p.strip()]
    hits = []
    for f in files:
        f = f.strip().removeprefix("./")
        if not f:
            continue
        parts = f.split("/")
        for p in pats:
            if p.endswith("/"):
                if p.rstrip("/") in parts[:-1]:
                    hits.append(f)
                    break
            elif fnmatch.fnmatch(parts[-1], p) or fnmatch.fnmatch(f, p):
                hits.append(f)
                break
    return hits


def screenshots_section(body):
    """Return the text under the Screenshots heading (comments removed), or None."""
    lines = _COMMENT.sub("", body or "").splitlines()
    start = level = None
    for i, line in enumerate(lines):
        m = _HEADING.match(line)
        if m and m.group(2).strip().lower() == "screenshots":
            start, level = i, len(m.group(1))
            break
    if start is None:
        return None
    out = []
    for line in lines[start + 1:]:
        m = _HEADING.match(line)
        if m and len(m.group(1)) <= level:
            break
        out.append(line)
    return "\n".join(out)


def check_body(body):
    """Return (ok, reason) for a pull request body."""
    section = screenshots_section(body)
    if section is None:
        return False, "no Screenshots section"
    if _IMAGE.search(section):
        return True, "Screenshots section has a picture"
    for line in section.splitlines():
        if _NO_CHANGE.match(line):
            return True, "Screenshots section says No visible change with a reason"
    if not section.strip():
        return False, "Screenshots section is empty"
    return False, "Screenshots section has no picture and no 'No visible change: <reason>' line"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--body-file", required=True)
    ap.add_argument("--files-file", required=True)
    ap.add_argument("--patterns", default=DEFAULT_PATTERNS)
    a = ap.parse_args(argv)
    with open(a.body_file, encoding="utf-8") as fh:
        body = fh.read()
    with open(a.files_file, encoding="utf-8") as fh:
        files = fh.read().splitlines()
    hits = visible_files(files, a.patterns)
    if not hits:
        print("pass: no visible files changed (patterns: %s)" % a.patterns)
        return 0
    print("Visible files changed:")
    for h in hits[:20]:
        print("  " + h)
    if len(hits) > 20:
        print("  ... and %d more" % (len(hits) - 20))
    ok, why = check_body(body)
    if ok:
        print("pass: " + why)
        return 0
    print("FAIL: " + why)
    print("Add pictures under '## Screenshots' (see "
          "https://github.com/caboose-ai/.github/blob/main/docs/pr-screenshots.md) "
          "or write 'No visible change: <reason>'.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
