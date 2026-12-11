---
name: rtz-empowerment-list
description: Builds today's list of the Rinchen Terdzö empowerments from the Vajrayana Foundation Companion, as a searchable HTML page and a spreadsheet, with links to the Tsadra ritual texts and tsagli galleries. Use when someone asks for the Rinchen Terdzö (RTZ) empowerment list, schedule or wang list, what is given today or on a date, or what changed since an earlier list.
---

# Rinchen Terdzö Empowerment List

The official schedule is the Vajrayana Foundation's Empowerment Tracker. Its dates move as the empowerments are given, so every list is a snapshot of one day. The script below rebuilds the snapshot from the Companion's own data, the same way the Tracker does.

## Steps

1. **Run the script** with code execution, from this skill's folder:

   ```
   python3 scripts/build_list.py --out <outputs folder>/rtz-empowerments-<YYYY-MM-DD>
   ```

   Add `--save-json` when the person wants to compare with a later list; it also writes a `.json` file. Add `--previous <earlier .json>` when the person brings that file from an earlier run, to list what changed. Add `--timezone <IANA zone>` when the person names their own zone; the default is the transmission's, America/Los_Angeles.

   Done when it prints "Wrote" with 802 empowerments, or stops with one of the exit codes below.

2. **Handle the exit code.**
   - **0**: go on.
   - **2, BLOCKED**: code execution cannot reach `rctd-companion.vajrayana.org`. Tell the person to allow that domain for code execution in their Claude settings, then run again. The list comes only from the script's download; the Companion's files are too large for web fetch or search to read whole.
   - **3, DATA**: the Companion changed its files. Report the printed reason and stop.
   - A **WARNING** line means the date changes were not read: the files are still written, with the dates first planned and a note saying so. Tell the person.

3. **Deliver the files**: the `.html` page and the `.xlsx` spreadsheet (or `.csv` when openpyxl is missing), plus the `.json` when it was asked for.

4. **Report in a few lines**, from the script's output: the generation date, how many dates changed, the numbers given today, and the changes since the earlier list if there was one. Close with the reminder that dates must be checked in the Empowerment Tracker: https://rctd-companion.vajrayana.org/empowerment-tracker

## What the Files Hold

Each row: No., date, first planned date, English title, Tibetan title, section, Tsadra ritual text and tsagli gallery. Every file states its generation date and points to the Tracker.

- **Numbers** follow the original 802-entry sequence, numbered up to 815 with gaps the Companion keeps on purpose.
- **Empty links** stay empty: about 60 entries have no confirmed Tsadra text yet.
- **Tsagli galleries** belong to a text, so several empowerments of one cycle share a gallery.

## For Practitioners

These texts are for those who received the empowerments. For questions of meaning and practice, ask your Lama.
