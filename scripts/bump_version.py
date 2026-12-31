#!/usr/bin/env python3
"""Compute the next UOGW version and bump version metadata.

Used by .github/workflows/monthly-release.yml. Standard library only.

Version rule (continues the existing scheme):
  * The weekly release workflow bumps the minor number and writes two part tags (v1.19, v1.20).
  * The monthly release bumps the patch number and writes three part tags (v1.20.0, then v1.20.1).
  * A two part tag vX.Y is read as vX.Y.0, so the next monthly version after v1.21 is v1.21.1.

Usage:
  python3 scripts/bump_version.py --print-next          # print next version, e.g. 1.20.1
  python3 scripts/bump_version.py --set 1.20.1 --date 2027-01-01
"""
import argparse
import datetime
import json
import re
import subprocess
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
CT = ZoneInfo("America/Chicago")


def tags():
    out = subprocess.run(["git", "tag", "--list", "v[0-9]*"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    res = []
    for t in out.split():
        m = re.match(r"^v(\d+)\.(\d+)(?:\.(\d+))?$", t)
        if m:
            res.append((int(m.group(1)), int(m.group(2)), int(m.group(3) or 0)))
    return res


def next_version():
    ts = tags()
    if not ts:
        return "1.0.1"
    major, minor, patch = max(ts)
    return f"{major}.{minor}.{patch + 1}"


def set_version(version, date):
    cff = ROOT / "CITATION.cff"
    text = cff.read_text(encoding="utf-8")
    text = re.sub(r'^version:\s*".*"$', f'version: "{version}"', text, count=1, flags=re.M)
    text = re.sub(r'^date-released:\s*".*"$', f'date-released: "{date}"', text, count=1, flags=re.M)
    text = re.sub(r"(releases/tag/)v[0-9][0-9.]*", rf"\g<1>v{version}", text)
    text = re.sub(r"(Frozen release tag )v[0-9][0-9.]*", rf"\g<1>v{version}", text)
    cff.write_text(text, encoding="utf-8")

    cm = ROOT / "codemeta.json"
    data = json.loads(cm.read_text(encoding="utf-8"))
    data["version"] = version
    data["dateModified"] = date
    cm.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    zp = ROOT / ".zenodo.json"
    if zp.exists():
        z = json.loads(zp.read_text(encoding="utf-8"))
        old = str(z.get("version", ""))
        z["version"] = version
        z["publication_date"] = date
        if "title" in z:
            z["title"] = re.sub(r"v[0-9][0-9.]*$", f"v{version}", z["title"])
        if old and "description" in z:
            z["description"] = z["description"].replace(f"Version {old} ", f"Version {version} ")
        zp.write_text(json.dumps(z, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--print-next", action="store_true")
    ap.add_argument("--set")
    ap.add_argument("--date", default=datetime.datetime.now(CT).date().isoformat())
    a = ap.parse_args()
    if a.print_next:
        print(next_version())
    if a.set:
        if not re.match(r"^\d+\.\d+\.\d+$", a.set):
            raise SystemExit("version must look like 1.20.1")
        set_version(a.set, a.date)
        print(f"set version {a.set} ({a.date})")


if __name__ == "__main__":
    main()
