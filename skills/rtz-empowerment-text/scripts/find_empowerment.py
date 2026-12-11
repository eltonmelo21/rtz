#!/usr/bin/env python3
"""Find a Rinchen Terdzö empowerment and the link to its Tsadra ritual text.

Reads the public data of the Vajrayana Foundation Companion
(rctd-companion.vajrayana.org) as data only (the site's JavaScript is never
run), applies the published date changes the way the Empowerment Tracker does,
and prints the matching empowerments.

The query can be:
  196                 an empowerment number
  2026-12-01          a date (current schedule), or "today"
  MA-008              a Tsadra code or link: the empowerments that use that text
  "dorje drolo"       words of the English or Tibetan title

Usage:
  python3 find_empowerment.py 196
  python3 find_empowerment.py today --timezone Europe/Berlin
  python3 find_empowerment.py "kusum rigdu" --json
  python3 find_empowerment.py 78 --source-dir saved/

--source-dir reads saved copies named site-data.js, tsakli-links.json and
status.json instead of downloading.

Exit codes: 0 found, 1 no match, 2 download blocked or failed,
3 data not as expected.
"""
import argparse, datetime, json, os, re, sys, unicodedata, urllib.error, urllib.request
from zoneinfo import ZoneInfo

VERSION = "2026.12.11c"
BASE = "https://rctd-companion.vajrayana.org"
TRACKER = BASE + "/empowerment-tracker"
SOURCES = {  # key: (path on the site, file name in --source-dir)
    "site": ("/data/site-data.js", "site-data.js"),
    "tsakli": ("/data/tsakli-links.json", "tsakli-links.json"),
    "status": ("/api/status", "status.json"),
}
# The Companion moves these entries itself: Dec 3 is a scheduled break.
BREAK_FIX = {"2026-12-03": ("2026-12-04", {205, 206, 207, 208, 209})}
DEFAULT_TZ = "America/Los_Angeles"  # the transmission is given from California
EXPECTED_ROWS = 802
MAX_SHOWN = 15
CODE = re.compile(r"Terdzo-[A-Z]+-\d+(?:-\d+)?", re.I)


def fetch(key, source_dir):
    path, saved = SOURCES[key]
    if source_dir:
        with open(os.path.join(source_dir, saved), encoding="utf-8") as f:
            return f.read()
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "rtz-empowerment-text/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8")


def parse_js_object(text, marker):
    """Read the JSON object assigned after `marker`, without executing anything."""
    start = text.index("{", text.index(marker))
    obj, _ = json.JSONDecoder().raw_decode(text[start:])
    return obj


def plain(s):
    """Lower case, accents removed, only letters, digits and Tibetan."""
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9ༀ-࿿]+", " ", s).strip()


def code_of(link):
    m = CODE.search(link or "")
    return m.group(0) if m else ""


def build_rows(site, tsakli, overrides):
    entries = tsakli.get("entries", {})
    moved = {int(o["empowermentNumber"]): o for o in overrides}
    rows = []
    for r in site["schedule"]:
        n = int(r["empowermentNumber"])
        entry = entries.get(str(n), {})
        texts, galleries = [], []
        for s in entry.get("sets", []):
            if s.get("text") and s["text"] not in texts:
                texts.append(s["text"])
            if s.get("gallery") and s["gallery"] not in galleries:
                galleries.append(s["gallery"])
        date = r["date"]
        if n in moved:
            date = moved[n]["date"]
            fix = BREAK_FIX.get(date)
            if fix and n in fix[1]:
                date = fix[0]
        rows.append({
            "number": n, "date": date, "first_planned": r["date"],
            "section": r.get("section", ""), "subsection": r.get("subsection", ""),
            "title_en": r.get("title", ""), "title_bo": r.get("tibetan", ""),
            "link_status": entry.get("status", "No entry"),
            "texts": [{"code": code_of(t), "link": t} for t in texts],
            "tsagli_galleries": galleries,
        })
    return rows


def match(rows, query, today):
    q = query.strip()
    if q.lower() == "today":
        q = today
    if re.fullmatch(r"#?\d{1,3}", q):
        n = int(q.lstrip("#"))
        return "number", [r for r in rows if r["number"] == n]
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", q):
        return "date", [r for r in rows if r["date"] == q]
    m = re.search(r"(?:Terdzo-)?([A-Z]+-\d+(?:-\d+)?)\b", q, re.I)
    if m and ("tsadra" in q.lower() or re.fullmatch(r"(?:Terdzo-)?[A-Z]+-\d+(?:-\d+)?", q, re.I)):
        code = "Terdzo-" + m.group(1).upper()
        return "code", [r for r in rows if any(t["code"].lower() == code.lower() for t in r["texts"])]
    words = plain(q).split()
    if not words:
        return "title", []
    scored = []
    for r in rows:
        hay = plain(r["title_en"] + " " + r["title_bo"])
        hits = sum(1 for w in words if w in hay)
        if hits:
            scored.append((-hits, r["number"], r))
    best = min((s[0] for s in scored), default=0)
    return "title", [s[2] for s in sorted(scored) if s[0] == best]


def show(r):
    lines = [f"No. {r['number']}: {r['title_en']}",
             f"  Tibetan: {r['title_bo']}",
             f"  Date: {r['date']}" + (f" (first planned {r['first_planned']})" if r["date"] != r["first_planned"] else ""),
             f"  Section: {r['section']}" + (f", {r['subsection']}" if r["subsection"] else "")]
    if r["texts"]:
        for t in r["texts"]:
            lines.append(f"  Ritual text: {t['code']} {t['link']}")
    else:
        lines.append(f"  Ritual text: none confirmed in the Companion (status: {r['link_status']})")
    for g in r["tsagli_galleries"]:
        lines.append(f"  Tsagli gallery: {g}")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query", help="number, date (YYYY-MM-DD or today), Tsadra code or link, or title words")
    ap.add_argument("--json", action="store_true", help="print the matches as JSON")
    ap.add_argument("--source-dir", help="folder with saved site-data.js, tsakli-links.json and status.json")
    ap.add_argument("--timezone", default=DEFAULT_TZ, help=f"time zone for 'today' (default {DEFAULT_TZ})")
    a = ap.parse_args()

    try:
        site = parse_js_object(fetch("site", a.source_dir), "RTZ_EMBEDDED_DATA")
        tsakli = json.loads(fetch("tsakli", a.source_dir))
    except (urllib.error.URLError, OSError) as err:
        print(f"BLOCKED: could not download from {BASE} ({err}).")
        print("If code execution has limited network access, allow the domain rctd-companion.vajrayana.org and run again.")
        return 2
    except (ValueError, KeyError) as err:
        print(f"DATA: the Companion files are not in the expected format ({err}). The site may have changed.")
        return 3
    try:
        overrides = json.loads(fetch("status", a.source_dir)).get("scheduleOverrides", [])
        live = True
    except Exception as err:  # the Tracker itself falls back to the saved dates
        print(f"WARNING: the published date changes could not be read ({err}). Dates are the ones first planned.")
        overrides, live = [], False

    try:
        rows = build_rows(site, tsakli, overrides)
    except (KeyError, ValueError, TypeError) as err:
        print(f"DATA: the Companion files are not in the expected format ({err}). The site may have changed.")
        return 3
    if len(rows) != EXPECTED_ROWS:
        print(f"DATA: expected {EXPECTED_ROWS} empowerments, found {len(rows)}. The site may have changed.")
        return 3

    today = datetime.datetime.now(ZoneInfo(a.timezone)).date().isoformat()
    kind, found = match(rows, a.query, today)

    if a.json:
        print(json.dumps({"version": VERSION, "retrieved": today, "dates_live": live, "query": a.query,
                          "matched_by": kind, "count": len(found), "tracker": TRACKER,
                          "matches": found[:MAX_SHOWN]}, ensure_ascii=False, indent=1))
    else:
        print(f"rtz-empowerment-text version {VERSION}. Companion data read on {today}"
              + ("" if live else ", without the date changes") + ".")
        print(f"Query {a.query!r}, matched by {kind}: {len(found)} found.")
        for r in found[:MAX_SHOWN]:
            print()
            print(show(r))
        if len(found) > MAX_SHOWN:
            print(f"\n... and {len(found) - MAX_SHOWN} more. Ask for more precise words or the number.")
        print(f"\nCheck dates in the Empowerment Tracker: {TRACKER}")
    return 0 if found else 1


if __name__ == "__main__":
    sys.exit(main())
