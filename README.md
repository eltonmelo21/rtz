# RTZ

**A toolkit to find and read the texts of the Rinchen Terdzö empowerments**

<img src="docs/images/jamgon-kongtrul-thangka.jpg" alt="Thangka of Jamgön Kongtrul Lodrö Thaye seated on a cushion, under a rainbow, with lotuses bearing a book and a vase" width="400">

*Jamgön Kongtrul Lodrö Thaye, who compiled the Rinchen Terdzö.*

Community notes for practitioners who receive the empowerments of the Rinchen Terdzö 2026–2027 and want to find and read the texts connected with them.

## Where to Start

First, please read [who these texts are for](#please-read-first). Then choose one of 3 ways:

1. **[The Primer](primer.md): copy and paste.** Find the ritual text in the Empowerment Tracker, copy the Tibetan from the Tsadra page and paste it into Claude with a ready prompt. Nothing to install, and it works on any device, also on a phone. If you use Chrome with the Claude in Chrome extension, you can [give Claude the link](primer.md#another-way-give-claude-the-link) instead of copying.
2. **[The text of an empowerment](docs/empowerment-text.md): a skill that does the steps for you.** Give Claude the number, title or date of an empowerment. Claude finds the ritual text, checks that it is the right page and gives you the translation as a file. You install it once.
3. **[Today's empowerment list](docs/empowerment-list.md): a skill for the schedule.** Claude builds the list of all the empowerments, with their dates and the links to their texts and tsaglis, as a page and a spreadsheet, for the day you ask. You install it once.

The 2 skills need code execution turned on in Claude; their guides show how, step by step.

In a few volumes, the code in the Tsadra page address does not match the text number: [a small note on Tsadra page codes](primer.md#a-small-note-on-tsadra-page-codes) shows how to find the right page.

## Please Read First

> [!IMPORTANT]
> This guide is for practitioners who have received the empowerments.

- Please do not share translations openly, on websites or in open groups.
- If you do share them, do so only in closed study groups, with practitioners who have received the corresponding empowerments of the Rinchen Terdzö.
- We trust each practitioner to keep the samaya they took on with these empowerments.
- AI translations can be wrong. For questions of meaning and practice, please ask your Lama.

## What Is the Rinchen Terdzö

The Rinchen Terdzö (རིན་ཆེན་གཏེར་མཛོད), the Great Treasury of Rediscovered Teachings, is a collection of the treasure teachings, terma (གཏེར་མ), of Guru Rinpoche.

It was compiled in the 19th century by Jamgön Kongtrul Lodrö Thaye, with the help of Jamyang Khyentse Wangpo, as part of the non-sectarian Rimé movement. It is one of Kongtrul's Five Great Treasuries.

Each treasure cycle in the collection may have several texts:

- **Sādhana:** the practice text.
- **Empowerment ritual:** the vajra master's text to give the empowerment.
- **Supporting texts:** lineage prayers, instructions and offerings to the protectors.

To learn more:

- **Rigpa Wiki:** [Rinchen Terdzö](https://rigpawiki.org/index.php?title=Rinchen_Terdz%C3%B6)
- **Vajrayana Foundation Companion:** [Start Here](https://rctd-companion.vajrayana.org/start-here), [Collection Guide](https://rctd-companion.vajrayana.org/collection-guide), [Text Library](https://rctd-companion.vajrayana.org/text-library) and [Cycles](https://rctd-companion.vajrayana.org/cycles)
- **Tsadra Foundation:** [RTZ Outline](https://rtz.tsadra.org/index.php/RTZ_Outline) and [Archivist's Introduction](https://rtz.tsadra.org/index.php/Archivist%27s_Introduction)

## Why This Repository Exists

From November 2026, the Vajrayana Foundation is offering the empowerments, wang (དབང), and reading transmissions, lung (ལུང), of the Rinchen Terdzö, with online participation. Every day brings several empowerments, and many participants want to read the texts connected with them.

Two resources make this possible:

- **The official schedule** is the Vajrayana Foundation's [Empowerment Tracker](https://rctd-companion.vajrayana.org/empowerment-tracker).
- **The Tibetan texts and tsaglis (empowerment cards)** are in the Tsadra Foundation's [Rinchen Terdzö catalogue](https://rtz.tsadra.org/), based on the Shechen edition.

This repository shows how to connect the schedule to the texts.

> [!NOTE]
> In a few volumes of the Tsadra catalogue, the code in the page address does not match the text number in the volume. The [Primer](primer.md#a-small-note-on-tsadra-page-codes) shows how to find the right page.

## What's Here

- **[`primer.md`](primer.md):** a step-by-step guide to copy and paste, with a ready prompt for Claude and real examples.
- **[`docs/empowerment-text.md`](docs/empowerment-text.md):** the `rtz-empowerment-text` skill, which finds the ritual text of an empowerment and translates it into a file, as in the primer. Its code is in [`skills/rtz-empowerment-text`](skills/rtz-empowerment-text).
- **[`docs/empowerment-list.md`](docs/empowerment-list.md):** the `rtz-empowerment-list` skill, which builds the day's list of the empowerments as a page and a spreadsheet. Its code is in [`skills/rtz-empowerment-list`](skills/rtz-empowerment-list).

> [!TIP]
> Use the link the Tracker gives you, and check the title at the top of the Tsadra page before you copy the text.

## Thanks

With deep gratitude to **Tulku Thadral Rinpoche**, who is bestowing these empowerments online, a historic offering for practitioners around the world.

This work would not exist without the generosity of many people.

- **The Vajrayana Foundation**, for offering the Rinchen Terdzö and for the Empowerment Tracker, which makes it possible to follow each empowerment day by day.
- **The Tsadra Foundation**, for making the whole Rinchen Terdzö available online, with the Tibetan texts in Unicode.
- **The members of the Rinchen Terdzö WhatsApp group**, whose questions, notes and translations made this possible.

Special thanks to:

- **Aaron**, for the live translations during the transmissions.
- **Alvin**, for the mantras.
- **Anton**, for the format of the AI translation documents of the empowerments.
- **Kirk**, who asked for this primer.

## Contributing

Found a wrong link, another volume where the numbers differ, or a better prompt? Please open an [issue](https://github.com/eltonmelo21/rtz/issues).

## You May Also Like

- [Pecha](https://github.com/eltonmelo21/pecha): a Claude skill that lays out texts from Lotsawa House as traditional Tibetan pechas, ready to print.
- [Treasury Navigator](https://starborn.github.io/TreasuriesNavigator/): a study aid that summarizes the English translations of Tibetan Buddhist treasuries, such as the Rinchen Terdzö and the Longchen Nyingtik, with links to the Lotsawa House texts.

*Shared by participants as a study aid. For official information, please refer to the Vajrayana Foundation and the Tsadra Foundation.*

---

Made with 🙏 in Osasco, São Paulo, Brazil 🙂
