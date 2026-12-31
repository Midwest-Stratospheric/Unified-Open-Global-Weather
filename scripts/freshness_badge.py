#!/usr/bin/env python3
"""Write shields.io endpoint badges for UOGW data freshness and version.

Reads status/last_update.json (rebuilt by the catalog automation) and CITATION.cff.
Writes status/freshness-badge.json and status/version-badge.json.
Standard library only. Used by .github/workflows/data-freshness-badge.yml.
"""
import datetime
import json
import re
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]


def parse(ts):
    return datetime.datetime.fromisoformat(ts.replace("Z", "+00:00"))


def age_text(hours):
    if hours < 1:
        return "under 1 hour ago"
    if hours < 48:
        h = int(round(hours))
        return f"{h} hour{'s' if h != 1 else ''} ago"
    d = int(hours // 24)
    return f"{d} days ago"


def main():
    now = datetime.datetime.now(datetime.timezone.utc)
    src = ROOT / "status" / "last_update.json"
    badge = {"schemaVersion": 1, "label": "data freshness", "message": "unknown", "color": "lightgrey"}
    try:
        data = json.loads(src.read_text(encoding="utf-8"))
        gen = parse(data["generated_at_utc"])
        hours = (now - gen).total_seconds() / 3600
        ok_flags = [v.get("ok") for v in data.get("sources", {}).values() if isinstance(v, dict) and v.get("ok") is not None]
        healthy = all(ok_flags) if ok_flags else True
        if hours <= 36 and healthy:
            color = "brightgreen"
        elif hours <= 72:
            color = "yellow"
        else:
            color = "red"
        stamp = gen.astimezone(ZoneInfo("America/Chicago")).strftime("%b %-d, %-I:%M %p CT")
        msg = "updated " + stamp
        if not healthy:
            msg += ", check status"
        badge.update({"message": msg, "color": color, "generated_at_utc": data["generated_at_utc"]})
    except Exception as e:  # keep a valid badge even if the status file is missing
        badge["message"] = "status unavailable"
    (ROOT / "status" / "freshness-badge.json").write_text(json.dumps(badge, indent=2) + "\n", encoding="utf-8")

    version = "unknown"
    cff = ROOT / "CITATION.cff"
    if cff.exists():
        m = re.search(r'^version:\s*"?([^"\n]+)"?\s*$', cff.read_text(encoding="utf-8"), re.M)
        if m:
            version = m.group(1).strip()
    vb = {"schemaVersion": 1, "label": "UOGW", "message": f"v{version}", "color": "0a1628"}
    (ROOT / "status" / "version-badge.json").write_text(json.dumps(vb, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"freshness": badge, "version": vb}))


if __name__ == "__main__":
    main()
