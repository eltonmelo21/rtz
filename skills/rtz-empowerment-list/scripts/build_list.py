#!/usr/bin/env python3
"""Build today's list of the Rinchen Terdzö empowerments.

Downloads the public data of the Vajrayana Foundation Companion
(rctd-companion.vajrayana.org), reads it as data only (the site's
JavaScript is never run), applies the published date changes the way
the Companion's Empowerment Tracker does, and writes:

  <name>.html  one page with search and filters
  <name>.xlsx  the same list as a spreadsheet (CSV if openpyxl is missing)
  <name>.json  only with --save-json: the rows, for a later --previous

Usage:
  python3 build_list.py --out rtz-empowerments
  python3 build_list.py --out rtz-empowerments --save-json
  python3 build_list.py --out rtz-empowerments --previous old.json --save-json
  python3 build_list.py --out rtz-empowerments --source-dir saved/

--source-dir reads saved copies named site-data.js, tsakli-links.json
and status.json instead of downloading.

Exit codes: 0 done, 2 download blocked or failed, 3 data not as expected.
"""
import argparse, datetime, json, os, sys, urllib.error, urllib.request
from zoneinfo import ZoneInfo

VERSION = "2026.12.11"
BASE = "https://rctd-companion.vajrayana.org"
TRACKER = BASE + "/empowerment-tracker"
SOURCES = {  # key: (path on the site, file name in --source-dir)
    "site": ("/data/site-data.js", "site-data.js"),
    "tsakli": ("/data/tsakli-links.json", "tsakli-links.json"),
    "status": ("/api/status", "status.json"),
}
# The Companion moves these entries itself: Dec 3 is a scheduled break.
BREAK_FIX = {"2026-12-03": ("2026-12-04", {205, 206, 207, 208, 209})}
# The transmission is given from Santa Cruz, California.
DEFAULT_TZ = "America/Los_Angeles"
EXPECTED_ROWS = 802
TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "template.html")
COLUMNS = ["No.", "Date", "First Planned", "English Title", "Tibetan Title", "Section", "Tsadra Text", "Tsagli Gallery"]


def notice(generated):
    return (f"Generated on {generated} with the data available that day. The schedule is updated "
            f"as the empowerments are given: always check dates in the official Empowerment Tracker, {TRACKER}")


def fetch(key, source_dir):
    path, saved = SOURCES[key]
    if source_dir:
        with open(os.path.join(source_dir, saved), encoding="utf-8") as f:
            return f.read()
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "rtz-empowerment-list/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8")


def parse_js_object(text, marker):
    """Read the JSON object assigned after `marker`, without executing anything."""
    start = text.index("{", text.index(marker))
    obj, _ = json.JSONDecoder().raw_decode(text[start:])
    return obj


def build_rows(site, tsakli, overrides):
    entries = tsakli.get("entries", {})
    moved = {int(o["empowermentNumber"]): o for o in overrides}
    rows = []
    for r in site["schedule"]:
        n = int(r["empowermentNumber"])
        texts, galleries = [], []
        for s in entries.get(str(n), {}).get("sets", []):
            if s.get("text") and s["text"] not in texts:
                texts.append(s["text"])
            if s.get("gallery") and s["gallery"] not in galleries:
                galleries.append(s["gallery"])
        date, note = r["date"], ""
        if n in moved:
            date, note = moved[n]["date"], moved[n].get("note", "")
            fix = BREAK_FIX.get(date)
            if fix and n in fix[1]:
                date = fix[0]
        rows.append({
            "n": n, "date": date, "planned": r["date"], "note": note,
            "section": r.get("section", ""), "en": r.get("title", ""), "bo": r.get("tibetan", ""),
            "texts": texts, "tsagli": galleries,
        })
    rows.sort(key=lambda x: (x["date"], x["n"]))
    dates = sorted({x["date"] for x in rows})
    for x in rows:
        x["day"] = dates.index(x["date"]) + 1
    return rows


def check(rows):
    nums = [r["n"] for r in rows]
    problems = []
    if len(rows) != EXPECTED_ROWS:
        problems.append(f"expected {EXPECTED_ROWS} rows, found {len(rows)}")
    if len(set(nums)) != len(nums):
        problems.append("repeated empowerment numbers")
    if any(not r["date"] or not r["en"] for r in rows):
        problems.append("rows without a date or an English title")
    return problems


def diff(old, new):
    o = {r["n"]: r for r in old}  # compare by fixed number, never by position
    out = []
    for r in new:
        p = o.get(r["n"])
        if not p:
            out.append(f"No. {r['n']}: new entry")
            continue
        for k, label in (("date", "date"), ("en", "English title"), ("bo", "Tibetan title"),
                         ("texts", "text links"), ("tsagli", "tsagli links")):
            if p.get(k) != r.get(k):
                out.append(f"No. {r['n']}: {label} changed from {p.get(k)} to {r.get(k)}")
    out += [f"No. {n}: removed" for n in sorted(set(o) - {r['n'] for r in new})]
    return out


def write_html(path, rows, generated, live):
    with open(TEMPLATE, encoding="utf-8") as f:
        html = f.read()
    payload = json.dumps({"retrieved": generated, "live": live, "version": VERSION, "rows": rows}, ensure_ascii=False).replace("</", "<\\/")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html.replace("/*__DATA__*/null", payload))


def table(rows):
    for r in rows:
        yield [r["n"], r["date"], r["planned"], r["en"], r["bo"], r["section"], " ".join(r["texts"]), " ".join(r["tsagli"])]


def write_sheet(base, rows, generated):
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Alignment, Font, PatternFill
    except ImportError:
        import csv
        path = base + ".csv"
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerows([[notice(generated)], [], COLUMNS, *table(rows)])
        return path
    wb = Workbook()
    ws = wb.active
    ws.title = f"Empowerments {generated}"
    ws["A1"] = notice(generated) + f" (rtz-empowerment-list, version {VERSION})"
    ws["A1"].font = Font(bold=True)
    ws["A1"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells("A1:H1")
    ws.row_dimensions[1].height = 36
    ws.append([])
    ws.append(COLUMNS)
    for c in ws[3]:
        c.font = Font(bold=True)
        c.fill = PatternFill("solid", fgColor="F3F3F3")
    for row in table(rows):
        row[1] = datetime.date.fromisoformat(row[1])
        row[2] = datetime.date.fromisoformat(row[2])
        ws.append(row)
        i = ws.max_row
        ws.cell(i, 2).number_format = ws.cell(i, 3).number_format = "yyyy-mm-dd"
        for col in (7, 8):  # the first link of each cell is clickable
            v = ws.cell(i, col).value
            if v:
                ws.cell(i, col).hyperlink = v.split()[0]
    for col, width in zip("ABCDEFGH", (7, 12, 13, 60, 50, 12, 48, 48)):
        ws.column_dimensions[col].width = width
    ws.freeze_panes = "A4"
    ws.auto_filter.ref = f"A3:H{ws.max_row}"
    path = base + ".xlsx"
    wb.save(path)
    return path


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, help="output path without extension")
    ap.add_argument("--source-dir", help="folder with saved site-data.js, tsakli-links.json and status.json")
    ap.add_argument("--previous", help="JSON from an earlier run, to list what changed")
    ap.add_argument("--save-json", action="store_true", help="also write <out>.json, for a later --previous")
    ap.add_argument("--timezone", default=DEFAULT_TZ, help=f"time zone for the generation date (default {DEFAULT_TZ})")
    a = ap.parse_args()
    base = a.out[:-5] if a.out.endswith(".html") else a.out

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
        print(f"WARNING: the published date changes could not be read ({err}). Using the dates first planned.")
        overrides, live = [], False

    rows = build_rows(site, tsakli, overrides)
    problems = check(rows)
    if problems:
        print("DATA: " + "; ".join(problems) + ". The site may have changed.")
        return 3

    generated = datetime.datetime.now(ZoneInfo(a.timezone)).date().isoformat()
    write_html(base + ".html", rows, generated, live)
    sheet = write_sheet(base, rows, generated)
    written = [base + ".html", sheet]
    if a.save_json:
        with open(base + ".json", "w", encoding="utf-8") as f:
            json.dump(rows, f, ensure_ascii=False)
        written.append(base + ".json")

    moved = sum(1 for r in rows if r["date"] != r["planned"])
    linked = sum(1 for r in rows if r["texts"])
    today = [r["n"] for r in rows if r["date"] == generated]
    print(f"rtz-empowerment-list version {VERSION}")
    print(f"Generated {generated}: {len(rows)} empowerments, numbered {min(r['n'] for r in rows)} to {max(r['n'] for r in rows)}")
    print(f"Published date changes: {len(overrides) if live else 'not read, dates first planned'}; entries on a new date: {moved}")
    print(f"With text link: {linked}. Without: {len(rows) - linked}")
    print(f"Today ({generated}): {', '.join(map(str, today)) or 'no empowerments listed'}")
    print("Wrote " + ", ".join(written))
    if a.previous:
        with open(a.previous, encoding="utf-8") as f:
            changes = diff(json.load(f), rows)
        print(f"Changes since previous run: {len(changes)}")
        for c in changes:
            print(" -", c)
    return 0


if __name__ == "__main__":
    sys.exit(main())
