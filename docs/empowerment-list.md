# Today's Empowerment List

**A Claude skill that builds the list of the Rinchen Terdzö empowerments for the day you ask**

[Download rtz-empowerment-list-2026.12.11.skill](https://github.com/eltonmelo21/rtz/releases/download/v2026.12.11/rtz-empowerment-list-2026.12.11.skill)

![The list in a computer browser: the notice with the generation date, the search box and filters, and the empowerments of one day, each with its English and Tibetan titles and its links](images/empowerment-list-desktop.png)

## Why This Skill Exists

Losang, a fellow practitioner, asked for one document with all the empowerments, their dates and the links to their texts. Such lists already circulate, but the dates of the transmission move as the empowerments are given, and a list made one week is out of date the next.

So instead of one more list, this skill builds a new one whenever you ask, with the data the Vajrayana Foundation publishes that day.

> [!IMPORTANT]
> Every list is a snapshot of the day it was made. The schedule keeps changing as the empowerments are given, so always check the dates in the official [Empowerment Tracker](https://rctd-companion.vajrayana.org/empowerment-tracker).

## What You Get

Two files, both in English and Tibetan:

1. **A page (`.html`)** that opens in any browser, on a computer or a phone. It shows the empowerments grouped by day, and you can:
   - search by title, in English or Tibetan, by number or by Terdzö code, such as `MA-008`;
   - choose a date, a section (Mahāyoga, Anuyoga, Atiyoga) or only the entries with a text link;
   - press **Today** to see the empowerments of the day;
   - open the ritual text and the tsaglis (empowerment cards) of each empowerment in the Tsadra catalogue.
2. **A spreadsheet (`.xlsx`)** with the same list, to sort, filter or print.

Each row has: the number, the date, the date first planned (when it moved), the English and Tibetan titles, the section, the link to the ritual text and the link to the tsagli gallery.

![The same list on a phone](images/empowerment-list-phone.png)

Good to know:

- **Numbers** follow the original sequence of the transmission. They go up to 815, and some numbers are missing on purpose, as in the Tracker.
- **Some entries have no text link yet**, about 60 today. The link appears when the Vajrayana Foundation confirms it.
- **A tsagli gallery belongs to a text**, so several empowerments of one cycle may open the same gallery.

## What You Will Need

- A [Claude](https://claude.ai) account. Skills work on the Free, Pro, Max, Team and Enterprise plans ([Claude help](https://support.claude.com/en/articles/12512180-use-skills-in-claude), checked on 11 December 2026).
- Claude in the browser, in the Claude desktop app or in the phone app.

The menu names below are in English, as they appear in Claude. They may change.

## Part 1: Prepare Claude (First Time Only)

### 1. Turn On Code Execution

The skill runs a small program that downloads the data and builds the files.

1. In Claude, open **Settings**.
2. Go to **Capabilities**.
3. Turn on **Code execution and file creation** (in some versions it is called **Create and edit files**).
4. Then, under **Customize**, click **Skills** and check that skills are turned on.

### 2. Let Claude Reach the Vajrayana Foundation Site

The program downloads the data from `rctd-companion.vajrayana.org`. By default, code execution may reach only the sites that host programming packages, so this site may be blocked.

- **Free, Pro, Max and Ultra plans:** in **Settings**, **Capabilities**, turn on **Allow network egress** ([Claude help](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude), checked on 11 December 2026).
- **Team and Enterprise plans:** whoever manages the organisation's account goes to **Organization settings**, **Capabilities**, **Code execution**, and allows network egress to package managers and specific domains, adding `rctd-companion.vajrayana.org`, or to all domains.

If you skip this step and the site is blocked, the skill tells you so and stops. Nothing goes wrong: change the setting and ask again in a new conversation.

### 3. Download the Skill

1. Click [rtz-empowerment-list-2026.12.11.skill](https://github.com/eltonmelo21/rtz/releases/download/v2026.12.11/rtz-empowerment-list-2026.12.11.skill) to download the current version.
2. Keep the file in a folder that is easy to find, such as Downloads. You do not need to open it.

### 4. Add the Skill to Claude

1. In Claude, click your initials and name, then **Settings**. Under **Customize**, click **Skills**.
2. Click the **+** button and then **+ Create skill**.
3. Choose **Upload a skill**.
4. Upload the file you downloaded in step 3.
5. Check that the **rtz-empowerment-list** skill appears in the list with its switch on.

## Part 2: Get the List

### 5. Ask Claude

Open a new conversation and ask in your own words, for example:

```
Give me today's Rinchen Terdzö empowerment list.
```

If Claude does not use the skill, name it:

```
Use the rtz-empowerment-list skill to make today's list.
```

In a minute or so, Claude gives you the page and the spreadsheet, and tells you how many dates changed and which empowerments are given today.

### 6. Open the Files

- **The page:** download the `.html` file and open it in your browser. It works without internet; only the fonts need a connection, and without one the browser uses its own.
- **The spreadsheet:** download the `.xlsx` file and open it in Excel, Google Sheets or Numbers.

You can share both files with other practitioners. Each one says on top the day it was made.

### Compare With an Earlier List (Optional)

To see what changed since an earlier list, ask for a file to compare with later:

```
Make today's Rinchen Terdzö empowerment list and save the JSON for a later comparison.
```

Next time, attach that `.json` file and ask:

```
Make today's list and tell me what changed since this one.
```

Claude lists the empowerments that moved to another date and the text links that appeared.

## If Something Does Not Work

Most of the time, Claude explains what happened and what to do next. Nothing breaks, and the [Empowerment Tracker](https://rctd-companion.vajrayana.org/empowerment-tracker) is always there. Some cases you may meet:

- **Claude cannot reach the Vajrayana Foundation site.** Your Claude settings may not allow it yet. Do step 2, then ask again in a new conversation.
- **The list comes with the dates first planned.** Claude could not read the latest date changes that day, and the page says so on top. Ask again later, and meanwhile check the dates in the Tracker.
- **Claude says the site changed its data.** The Vajrayana Foundation may have changed how it publishes the schedule. If you can, let us know in an [issue](https://github.com/eltonmelo21/rtz/issues), so the skill can be updated.

## Update to a New Version

When a new version is published, the skill you installed stays as it is until you replace it, so you choose when to update. You can see which version you have at the foot of every page the skill makes, such as "version 2026.12.11". To move to a new version:

1. In **Settings**, under **Customize**, click **Skills** and then **rtz-empowerment-list**.
2. Turn off the switch, at the top.
3. Click the **...** button, next to the switch, and then **Delete**. Confirm with **Delete**.
4. Download the new file and upload it, as in steps 3 and 4.

Versions are named by date, as in `2026.12.11`. What changed in each one is in the [Changelog](empowerment-list-changelog.md).

## Where the Data Comes From

- **The schedule and the date changes** come from the Vajrayana Foundation [Companion](https://rctd-companion.vajrayana.org/start-here), the same data that the Empowerment Tracker shows. The skill reads them as data and changes nothing.
- **The texts and the tsaglis** are in the Tsadra Foundation [Rinchen Terdzö catalogue](https://rtz.tsadra.org/), based on the Shechen edition.

With gratitude to **Tulku Thadral Rinpoche**, who is bestowing these empowerments online, to the **Vajrayana Foundation** for the Companion and the Tracker, and to the **Tsadra Foundation** for the texts. Thanks to **Losang**, who asked for this list.

*Shared by participants as a study aid. For official information, please refer to the Vajrayana Foundation and the Tsadra Foundation.*

---

Made with 🙏 in Osasco, São Paulo, Brazil 🙂
