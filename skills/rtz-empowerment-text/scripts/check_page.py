#!/usr/bin/env python3
"""Check a Tsadra page the person copied or that Claude read in Chrome.

Reads the page text from a file (or stdin with "-"), finds the Tsadra code,
the volume, the "Text #" and the amount of Tibetan, and compares the code
with the one the Companion gives for the empowerment.

Usage:
  python3 check_page.py page.txt --expect Terdzo-NA-036
  python3 check_page.py - --expect Terdzo-NA-036 < page.txt

It also writes the page text, unchanged, to --save (optional), so a long
text can be read in parts.

Exit codes: 0 looks right, 1 something to confirm with the person,
4 no Tibetan text to translate.
"""
import argparse, re, sys

CODE = re.compile(r"Terdzo-[A-Z]+-\d+(?:-\d+)?", re.I)
TEXT_NO = re.compile(r"Text\s*#\s*(\d+)", re.I)
VOLUME = re.compile(r"Volume\s+(\d+)(?:\s*\(([^)]*)\))?", re.I)
TIBETAN = re.compile(r"[ༀ-࿿]")
MIN_TIBETAN = 300  # fewer Tibetan characters than this is a title, not a text


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page", help="file with the page text, or - for stdin")
    ap.add_argument("--expect", help="Tsadra code from the Companion, such as Terdzo-NA-036")
    ap.add_argument("--save", help="also write the page text to this file")
    a = ap.parse_args()

    text = sys.stdin.read() if a.page == "-" else open(a.page, encoding="utf-8").read()
    if a.save:
        with open(a.save, "w", encoding="utf-8") as f:
            f.write(text)

    codes = []
    for c in CODE.findall(text):
        if c.upper() not in (x.upper() for x in codes):
            codes.append(c)
    text_nos = sorted(set(TEXT_NO.findall(text)), key=int)
    volumes = sorted({(v, n) for v, n in VOLUME.findall(text)}, key=lambda x: int(x[0]))
    tib = len(TIBETAN.findall(text))

    print(f"Tsadra codes found: {', '.join(codes) or 'none'}")
    print(f"Volume: {', '.join(v + (f' ({n})' if n else '') for v, n in volumes) or 'not found'}")
    print(f"Text #: {', '.join(text_nos) or 'not found'}")
    print(f"Tibetan characters: {tib}")

    status = 0
    if tib < MIN_TIBETAN:
        print("NO TIBETAN: the page has no Tibetan text to translate (empty, or only a scanned PDF).")
        return 4
    if a.expect:
        if not codes:
            print(f"CONFIRM: no code in the text. Ask the person to check that the page is {a.expect}.")
            status = 1
        elif a.expect.upper() not in (c.upper() for c in codes):
            print(f"CONFIRM: the Companion gives {a.expect}, the page shows {', '.join(codes)}.")
            status = 1
        else:
            print(f"OK: the page code matches {a.expect}.")
    if len(text_nos) > 1:
        print("CONFIRM: more than one Text # in the text; the copy may cover more than one page.")
        status = 1
    elif not text_nos:
        print("NOTE: no Text # in the text; report it as not seen.")
    return status


if __name__ == "__main__":
    sys.exit(main())
