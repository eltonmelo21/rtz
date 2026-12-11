# A Simple Primer: Reading the Empowerment Texts with AI

For anyone who wants to read the text of an empowerment they received, without being an AI expert.

> [!TIP]
> Prefer Claude to do these steps for you? The [rtz-empowerment-text](docs/empowerment-text.md) skill finds the text from the number, title or date of the empowerment and translates it with the same prompt.

## Before You Start

- Use this only for empowerments you have received.
- Please do not share translations openly, on websites or in open groups.
- If you do share them, do so only in closed study groups, with practitioners who have received the corresponding empowerments of the Rinchen Terdzö.
- We trust each practitioner to keep the samaya they took on with these empowerments.
- AI translations can be wrong. For questions of meaning and practice, please ask your Lama.

## Step 1: Find the Text

1. Open the Vajrayana Foundation's Empowerment Tracker: https://rctd-companion.vajrayana.org/empowerment-tracker. It is the official and up-to-date reference.
2. Find the empowerment by date, or with the "Previous day" and "Next day" buttons, and click it.
3. In the panel that opens, under "Catalog links", open the "Related Ritual Text". It leads to the Tsadra page of the text, with a code such as `Terdzo-MA-033`.
4. Select everything from "Related Ritual Text" to the end of the Tibetan text, and copy it.

If you only have the code, the Tsadra page is `https://rtz.tsadra.org/index.php/` followed by the code.

Good to know:

- The ritual text is the vajra master's text to give the empowerment. It is not the daily practice (sādhana) of the cycle, which is often another text in the same volume.
- Some empowerments have no ritual link, for example some protector entrustments.
- Some Tsadra pages are empty or have only a scanned PDF, without Tibetan you can copy. In that case, there is nothing to paste yet.
- Always check that the code and title at the top of the Tsadra page match what you clicked.

### A Small Note on Tsadra Page Codes

The code in each page address, for example `Terdzo-NYA-011`, is a file name from the publisher, Shechen Publications. In most volumes it matches the text number, but not always, because some files contain more than one text.

Each text has 2 numbers:

- The **text number** in the volume, shown at the top of the page, for example "Volume 8 > Text #14". This is the reference.
- The **code** in the page address, for example `Terdzo-NYA-011`. This is only a file name.

Volumes where we found that they differ, so far:

1. **Volume 6 (ཆ cha)** (codes `Terdzo-CHA-...`): the code is 1 behind the text number. Text #13 is at `Terdzo-CHA-012`.
2. **Volume 8 (ཉ nya)** (codes `Terdzo-NYA-...`): after some drawings, the code is 3 behind the text number. Text #14 is at `Terdzo-NYA-011`, and Text #28 is at `Terdzo-NYA-025`.

So please do not guess a page from its number. Use the link the Tracker gives you, or the title in the Tsadra volume list, and check the "Text #" at the top of the page.

### Examples

- **#196, Dorje Drolö from Drikung's Profound Wisdom Mind.** Ritual text: https://rtz.tsadra.org/index.php/Terdzo-NA-036 (Volume 12 (ན na), Text #36). Here the ritual quotes the whole treasure sādhana inside it, so one page gives you both.
- **#78, Kusum Rikdü, by Jangdak Tashi Tobgyal.** Ritual text: https://rtz.tsadra.org/index.php/Terdzo-NYA-011 (Volume 8 (ཉ nya), Text #14). The practice itself is in another text of the same volume: https://rtz.tsadra.org/index.php/Terdzo-NYA-009 (Text #9).
- **#83, Pema Öbar, by Düdul Dorje.** The practice text is Volume 8 (ཉ nya), Text #28, at https://rtz.tsadra.org/index.php/Terdzo-NYA-025. Opening `Terdzo-NYA-028` instead gives a different text.
- **#61, the life-force entrustment for Shaza Khamoche.** No ritual link in the Tracker.

## Step 2: Ask Claude

Open a new chat in Claude, paste the prompt below, and paste the text you copied right after it.

> [!NOTE]
> Given the complexity of these texts, the preliminary tests were done with Claude Opus 5.5 at medium effort, and they gave good results for a first draft to review. Lighter models and lower effort were not tested. Please take great care with simpler models, such as Haiku, and with low effort.

```
I received this empowerment in the Rinchen Terdzö. Below is the Tibetan
ritual text from the Tsadra catalogue. Please:

1. Start with "About this text": full title, Terdzö code, cycle, tertön,
   author of the ritual, and where it was written, only as the text states.
2. Translate the whole text into clear, plain English, section by section,
   following the order of the original.
3. Keep mantras exactly as in the source, in Sanskrit transliteration.
4. Add a short table of the empowerments given: name, substance or object,
   mantra, and what it purifies or confers.
5. End with "Readings I am unsure of": every word or line you are not sure
   about, with the Tibetan.

Do not fill in missing passages, do not guess names or numbers, and say
clearly when something is not in the text.
```

## Step 3: Check

- Compare the mantras with the Tibetan.
- Read the "unsure" list before trusting any detail.
- If the text is long, ask Claude to continue from where it stopped.

## Another Way: Give Claude the Link

For a computer with Chrome open and the Claude in Chrome extension installed and connected. Claude opens the Tsadra page in your browser and reads the Tibetan itself, so you do not need to select and copy the text.

1. Find the empowerment in the Tracker and open the "Related Ritual Text", as in Step 1.
2. Copy the address of the Tsadra page.
3. Open a new chat in Claude, paste the prompt below, and replace `[PASTE THE TSADRA LINK HERE]` with the link you copied.
4. If Claude asks to use the Tsadra site in Chrome, allow it.

```
I received this empowerment in the Rinchen Terdzö. Please open this Tsadra
catalogue page in my Chrome browser and read the whole Tibetan ritual text:

[PASTE THE TSADRA LINK HERE]

Then:

1. Start with "About this text": full title, Terdzö code, cycle, tertön,
   author of the ritual, and where it was written, only as the text states.
2. Translate the whole text into clear, plain English, section by section,
   following the order of the original.
3. Keep mantras exactly as in the source, in Sanskrit transliteration.
4. Add a short table of the empowerments given: name, substance or object,
   mantra, and what it purifies or confers.
5. End with "Readings I am unsure of": every word or line you are not sure
   about, with the Tibetan.

Do not fill in missing passages, do not guess names or numbers, and say
clearly when something is not in the text.
```

Then check the result as in Step 3. If the answer looks like a short summary of the page, Claude could not use the extension: check that Chrome is open and the extension is connected, or use the copy and paste way above.

This way was tested on 11 December 2026 with `Terdzo-MA-008`.

With deep gratitude to **Tulku Thadral Rinpoche**, who is bestowing these empowerments online, a historic offering for practitioners around the world.

With gratitude to the Vajrayana Foundation, and to the Tsadra Foundation for making the Rinchen Terdzö available online.

Special thanks to:

- **Aaron**, for the live translations during the transmissions.
- **Alvin**, for the mantras.
- **Anton**, for the format of the AI translation documents of the empowerments.
- **Kirk**, whose request for a primer started this work.
- **Mort**, of the Tsadra Foundation, for his clarifications.

---

Made with 🙏 in Osasco, São Paulo, Brazil 🙂
