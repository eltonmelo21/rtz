# The Text of an Empowerment

**A Claude skill that finds the ritual text of a Rinchen Terdzö empowerment and translates it**

[Download rtz-empowerment-text-2026.12.11c.skill](https://github.com/eltonmelo21/rtz/releases/download/text-v2026.12.11c/rtz-empowerment-text-2026.12.11c.skill)

## Why This Skill Exists

The [Primer](../primer.md) shows how to find the text of an empowerment and ask Claude to translate it, step by step. This skill does the same steps for you: you give the number, the title or the date of an empowerment, and Claude finds the text, checks that it is the right page, and gives you the translation as a file.

It is the sister of the [empowerment list](empowerment-list.md) skill, and it reads the same data from the Vajrayana Foundation.

> [!IMPORTANT]
> This skill is for practitioners who have received the empowerments. Please do not share translations openly, on websites or in open groups. If you do share them, do so only in closed study groups, with practitioners who have received the corresponding empowerments. AI translations can be wrong: for questions of meaning and practice, please ask your Lama.

## What You Get

One file (`.md`), a text file that opens in any text editor and in apps such as Obsidian, with:

1. **The notices** about samaya and about the AI translation, at the top.
2. **The empowerment:** number, date, section, and the Tsadra page of the ritual text, with its volume and text number.
3. **About this text:** title, code, cycle, tertön, author and place, only as the text states.
4. **The translation**, section by section, in the order of the original, with the mantras as in the source.
5. **A table of the empowerments given:** name, substance or object, mantra, and what it purifies or confers.
6. **Readings I am unsure of:** the words and lines Claude is not sure about, with the Tibetan.

If you like, Claude also makes the translation as a PDF, a Word document or a Google Doc: Claude offers it at the end.

Good to know:

- **Some empowerments have no ritual text** in the Companion, for example some protector entrustments. The skill tells you so.
- **Some Tsadra pages have no Tibetan** you can copy, only a scanned PDF. Then there is nothing to translate yet.
- **Some empowerments have 2 or 3 texts.** Claude asks which one you want.

## How Claude Gets the Tibetan Text

The Tsadra site protects its pages from automatic downloads, and the skill respects that. So the Tibetan comes through your own browser, in one of 2 ways:

- **With Claude in Chrome:** if you use Chrome on a computer with the Claude in Chrome extension installed and connected, Claude opens the Tsadra page in your Chrome and reads it. If the site asks you to prove you are human, do it yourself in Chrome, and Claude reads the page again.
- **Copy and paste:** in any other case, Claude gives you the link. Open it, select everything from the title at the top to the end of the Tibetan text, copy it, and paste it into the chat. This works everywhere, also on a phone.

## What You Will Need

- A [Claude](https://claude.ai) account. Skills work on the Free, Pro, Max, Team and Enterprise plans ([Claude help](https://support.claude.com/en/articles/12512180-use-skills-in-claude), checked on 11 December 2026).
- Claude in the browser, in the Claude desktop app or in the phone app.
- Optional: Chrome with the Claude in Chrome extension, to skip the copy and paste.

> [!NOTE]
> Given the complexity of these texts, the preliminary tests were done with Claude Opus 5.5 at medium effort. Lighter models and lower effort were not tested. Please take great care with simpler models, such as Haiku, and with low effort.

The menu names below are in English, as they appear in Claude. They may change.

## Part 1: Prepare Claude (First Time Only)

If you already installed the [empowerment list](empowerment-list.md) skill, steps 1 and 2 are done: go to step 3.

### 1. Turn On Code Execution

The skill runs a small program that finds the empowerment and checks the page.

1. In Claude, open **Settings**.
2. Go to **Capabilities**.
3. Turn on **Code execution and file creation** (in some versions it is called **Create and edit files**).
4. Then, under **Customize**, click **Skills** and check that skills are turned on.

### 2. Let Claude Reach the Vajrayana Foundation Site

The program reads the schedule and the text links from `rctd-companion.vajrayana.org`. By default, code execution may reach only the sites that host programming packages, so this site may be blocked.

- **Free, Pro, Max and Ultra plans:** in **Settings**, **Capabilities**, turn on **Allow network egress** ([Claude help](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude), checked on 11 December 2026).
- **Team and Enterprise plans:** whoever manages the organisation's account goes to **Organization settings**, **Capabilities**, **Code execution**, and allows network egress to package managers and specific domains, adding `rctd-companion.vajrayana.org`, or to all domains.

If the site is blocked, the skill still works: Claude asks you for the Tsadra link, which you find in the [Empowerment Tracker](https://rctd-companion.vajrayana.org/empowerment-tracker), as in Step 1 of the [Primer](../primer.md#step-1-find-the-text).

### 3. Download the Skill

1. Click [rtz-empowerment-text-2026.12.11c.skill](https://github.com/eltonmelo21/rtz/releases/download/text-v2026.12.11c/rtz-empowerment-text-2026.12.11c.skill) to download the current version.
2. Keep the file in a folder that is easy to find, such as Downloads. You do not need to open it.

### 4. Add the Skill to Claude

1. In Claude, click your initials and name, then **Settings**. Under **Customize**, click **Skills**.
2. Click the **+** button and then **+ Create skill**.
3. Choose **Upload a skill**.
4. Upload the file you downloaded in step 3.
5. Check that the **rtz-empowerment-text** skill appears in the list with its switch on.

## Part 2: Get a Text

### 5. Ask Claude

Open a new conversation and ask in your own words, with the number, the title or the date of the empowerment. For example:

```
I received empowerment #196 of the Rinchen Terdzö. Please find its ritual text and translate it.
```

```
Translate the ritual text of today's first Rinchen Terdzö empowerment.
```

If Claude does not use the skill, name it:

```
Use the rtz-empowerment-text skill for empowerment #196.
```

Numbers are the most precise. Titles in the schedule are in English, so a Tibetan name written in phonetics, such as "Kusum Rikdü", may not be found: then give the number from the Tracker.

### 6. Give Claude the Text

- **With Claude in Chrome:** if Claude asks to use the Tsadra site in Chrome, allow it.
- **Copy and paste:** open the link Claude gives you, copy the page from the title to the end of the Tibetan text, and paste it into the chat.

### 7. Check and Read

Before translating, Claude checks that the page is the one the Companion links, and tells you the volume and the text number. If something does not match, Claude shows you what differs and asks before going on.

Then Claude gives you the `.md` file. Long texts may come in more than one reply: if Claude stops, ask it to continue.

At the end, Claude asks whether you would also like a PDF, a Word document or a Google Doc. Answer yes or no; the `.md` file is already yours either way.

For a Google Doc, Claude creates it in your Google Drive when Google Drive is connected to your Claude account. If it is not, Claude gives you a Word document instead: upload it to Google Drive and open it with Google Docs.

When you read:

- Compare the mantras with the Tibetan.
- Read the "unsure" list before trusting any detail.

### In Another Language

The translation is in English. For another language, ask for it, for example "in Portuguese". Claude translates from the Tibetan into English first and then into your language, and says so in the file.

## If Something Does Not Work

Most of the time, Claude explains what happened and what to do next. Nothing breaks, and you can always fall back on the [Primer](../primer.md). Some cases you may meet:

- **Claude cannot reach the Vajrayana Foundation site.** Your Claude settings may not allow it yet. Claude then asks you for the Tsadra link, which you find in the [Empowerment Tracker](https://rctd-companion.vajrayana.org/empowerment-tracker). If you prefer, do step 2 and ask again in a new conversation.
- **The empowerment has no ritual text yet.** The Companion has not confirmed a text for it. There is nothing to translate for now; the link may appear later.
- **The Tsadra page has no Tibetan to copy.** Some pages are empty or have only a scanned PDF. There is nothing to translate for now.
- **The page is not the one the Companion links.** It happens when another page was opened or copied. Open the link Claude gives you and copy again.
- **Claude gives only a short summary of the page.** Claude could not read it in Chrome. Check that Chrome is open and the extension is connected, or simply copy and paste.
- **Claude says the site changed its data.** The Vajrayana Foundation may have changed how it publishes the schedule. Give Claude the Tsadra link from the Tracker, and, if you can, let us know in an [issue](https://github.com/eltonmelo21/rtz/issues), so the skill can be updated.

## Update to a New Version

When a new version is published, the skill you installed stays as it is until you replace it, so you choose when to update. You can see which version you have in the Sources section of every translation, such as "version 2026.12.11c". To move to a new version:

1. In **Settings**, under **Customize**, click **Skills** and then **rtz-empowerment-text**.
2. Turn off the switch, at the top.
3. Click the **...** button, next to the switch, and then **Delete**. Confirm with **Delete**.
4. Download the new file and upload it, as in steps 3 and 4.

Versions are named by date, as in `2026.12.11`. What changed in each one is in the [Changelog](empowerment-text-changelog.md).

## Where the Data Comes From

- **The schedule and the text links** come from the Vajrayana Foundation [Companion](https://rctd-companion.vajrayana.org/start-here), the same data that the Empowerment Tracker shows. The skill reads them as data and changes nothing.
- **The Tibetan texts** are in the Tsadra Foundation [Rinchen Terdzö catalogue](https://rtz.tsadra.org/), based on the Shechen edition. The skill never downloads them by itself: they come through your browser.
- **The translation instructions** are the same as in the [Primer](../primer.md#step-2-ask-claude).

With gratitude to **Tulku Thadral Rinpoche**, who is bestowing these empowerments online, to the **Vajrayana Foundation** for the Companion and the Tracker, and to the **Tsadra Foundation** for the texts.

*Shared by participants as a study aid. For official information, please refer to the Vajrayana Foundation and the Tsadra Foundation.*

---

Made with 🙏 in Osasco, São Paulo, Brazil 🙂
