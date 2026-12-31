#!/usr/bin/env python3
"""Build CHANGELOG.md for Unified Open Global Weather (UOGW) from git history.

Runs inside GitHub Actions (monthly release workflow) and locally. Standard library only.

For every release tag (v1.1, v1.2, ... v1.20.0) it lists:
  * the release date (Central Time) and the GitHub release link,
  * catalog size and health checks copied from the published release notes, when present,
  * notable changes: conventional commits (feat, fix, docs, ci, release, ...) since the previous tag,
  * a count of automated data refresh commits.

Usage:
  python3 scripts/build_changelog.py                 # rewrite CHANGELOG.md from all tags
  python3 scripts/build_changelog.py --next 1.21.0   # also add a newest section for the next version
  python3 scripts/build_changelog.py --notes 1.21.0 --out notes.md   # release notes body for one version
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
CT = ZoneInfo("America/Chicago")
REPO = os.environ.get("GITHUB_REPOSITORY", "Midwest-Stratospheric/Unified-Open-Global-Weather")
CONV = re.compile(r"^(feat|fix|docs|release|ci|build|refactor|perf|test|style)(\([^)]*\))?!?:\s*(.+)$")
GROUPS = [
    ("Added", {"feat"}),
    ("Fixed", {"fix"}),
    ("Changed", {"refactor", "perf", "build", "style"}),
    ("Automation", {"ci"}),
    ("Documentation", {"docs"}),
    ("Release", {"release"}),
    ("Tests", {"test"}),
]
SKIP_SUBJECTS = {"test", "test push", "remove test file"}


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def clean(text):
    text = text.replace("\u2014", ": ").replace("\u2013", " to ")
    text = text.replace("Midwest Stratospheric Data Systems", "Aerostratospheric")
    text = text.replace("Midwest Stratospheric", "Aerostratospheric")
    return re.sub(r"\s+", " ", text).strip()


def vkey(tag):
    nums = [int(p) for p in re.findall(r"\d+", tag)]
    while len(nums) < 3:
        nums.append(0)
    return tuple(nums[:3])


def release_tags():
    tags = [t for t in git("tag", "--list", "v[0-9]*").split() if re.match(r"^v\d+(\.\d+){1,2}$", t)]
    return sorted(tags, key=vkey)


def github_releases():
    url = f"https://api.github.com/repos/{REPO}/releases?per_page=100"
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "uogw-changelog"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return {x["tag_name"]: x for x in json.load(r)}
    except Exception:
        return {}


def ct_date(iso):
    dt = datetime.datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(CT)
    return dt.strftime("%B %-d, %Y")


def tag_date(tag):
    iso = git("log", "-1", "--format=%cI", tag + "^{commit}").strip()
    return ct_date(iso)


def commits_between(start, end):
    rng = f"{start}..{end}" if start else end
    rows = []
    for line in git("log", "--reverse", "--format=%h%x09%s", rng).splitlines():
        if "\t" in line:
            h, s = line.split("\t", 1)
            rows.append((h, s))
    return rows


def notable(rows):
    buckets = {name: [] for name, _ in GROUPS}
    auto = 0
    for h, s in rows:
        if s.strip() in SKIP_SUBJECTS:
            continue
        m = CONV.match(s.strip())
        if not m:
            auto += 1
            continue
        kind = m.group(1)
        for name, kinds in GROUPS:
            if kind in kinds:
                buckets[name].append((h, clean(m.group(3))))
                break
    return buckets, auto


def contributors():
    path = ROOT / ".all-contributorsrc"
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    return data.get("contributors", [])


ROLE_NAMES = {
    "projectManagement": "maintenance",
    "code": "code",
    "data": "data",
    "doc": "documentation",
    "maintenance": "maintenance",
    "review": "quality assurance",
    "qualityAssurance": "quality assurance",
    "ideas": "ideas",
    "bug": "bug reports",
}


def contributor_lines():
    lines = []
    for c in contributors():
        roles = []
        for r in c.get("contributions", []):
            label = ROLE_NAMES.get(r, r)
            if label not in roles:
                roles.append(label)
        name = c["name"]
        if c.get("orcid"):
            name = f"{name} (ORCID {c['orcid']})"
        lines.append(f"- {name}: {', '.join(roles)}")
    return lines


def metric(body, pattern):
    m = re.search(pattern, body or "")
    return m.group(1).strip() if m else None


def section(title, date, rows, rel, compare_url=None):
    buckets, auto = notable(rows)
    out = [f"## {title}" + (f" ({date})" if date else ""), ""]
    body = (rel or {}).get("body") or ""
    facts = []
    ds = metric(body, r"Catalog datasets \| \*\*(\d+)")
    hc = metric(body, r"Health checks \| \*\*([^*]+)\*\*")
    if ds:
        facts.append(f"{ds} catalog datasets")
    if hc:
        facts.append(f"health checks {hc}")
    if facts:
        out.append("Release notes snapshot: " + ", ".join(facts) + ".")
        out.append("")
    any_notable = False
    for name, _ in GROUPS:
        items = buckets[name]
        if not items:
            continue
        any_notable = True
        out.append(f"### {name}")
        out.append("")
        for h, text in items:
            out.append(f"- {text} ({h})")
        out.append("")
    if not any_notable:
        out.append("No feature, fix, or documentation commits in this cycle.")
        out.append("")
    out.append(f"Automated data refresh and maintenance commits in this cycle: {auto}.")
    out.append("")
    links = []
    if rel and rel.get("html_url"):
        links.append(f"[GitHub release]({rel['html_url']})")
    if compare_url:
        links.append(f"[Compare]({compare_url})")
    if links:
        out.append(" | ".join(links))
        out.append("")
    cl = contributor_lines()
    if cl:
        out.append("### Contributors")
        out.append("")
        out.extend(cl)
        out.append("")
    return "\n".join(out)


def build(next_version=None):
    rels = github_releases()
    tags = release_tags()
    parts = [
        "# Changelog",
        "",
        "All notable changes to Unified Open Global Weather (UOGW), curated by Aerostratospheric Incorporated.",
        "",
        "This file is rebuilt from the git history and the published GitHub release notes by "
        "scripts/build_changelog.py, which runs in the monthly release workflow. Dates are Central Time. "
        "Routine automated data commits are counted, not listed one by one.",
        "",
    ]
    sections = []
    if next_version:
        last = tags[-1] if tags else None
        rows = commits_between(last, "HEAD")
        today = datetime.datetime.now(CT).strftime("%B %-d, %Y")
        sections.append(section(f"v{next_version}", today, rows, None,
                                f"https://github.com/{REPO}/compare/{last}...HEAD" if last else None))
    prev_map = {}
    start = None
    for t in tags:
        prev_map[t] = start
        start = t
    for t in reversed(tags):
        end = git("rev-parse", t + "^{commit}").strip()
        rows = commits_between(prev_map[t], end)
        rel = rels.get(t)
        date = ct_date(rel["published_at"]) if rel and rel.get("published_at") else tag_date(t)
        cmp_url = None
        if prev_map[t]:
            cmp_url = f"https://github.com/{REPO}/compare/{prev_map[t]}...{t}"
        sections.append(section(t, date, rows, rel, cmp_url))
    first = rels.get("uogw-2026-W34")
    if first:
        sections.append("\n".join([
            "## uogw-2026-W34 (" + ct_date(first["published_at"]) + ")",
            "",
            "First weekly release package, published before the numbered v1.x series.",
            "",
            f"[GitHub release]({first['html_url']})",
            "",
        ]))
    return "\n".join(parts) + "\n" + "\n".join(sections)


def notes_for(version):
    text = build(next_version=version)
    start = text.index(f"## v{version}")
    rest = text[start:]
    nxt = rest.find("\n## ", 1)
    body = rest if nxt == -1 else rest[:nxt]
    return body.strip() + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--next", help="version (without v) to add as the newest section from the last tag to HEAD")
    ap.add_argument("--notes", help="write only the release notes for this version")
    ap.add_argument("--out", default="CHANGELOG.md")
    a = ap.parse_args()
    if a.notes:
        Path(ROOT / a.out).write_text(notes_for(a.notes), encoding="utf-8")
    else:
        Path(ROOT / a.out).write_text(build(a.next), encoding="utf-8")
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
