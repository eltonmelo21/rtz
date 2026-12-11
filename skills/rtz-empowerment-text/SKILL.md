---
name: rtz-empowerment-text
description: Finds the Tsadra ritual text of a Rinchen Terdzö empowerment from its number, title or date, reads the Tibetan through the person's own Chrome or from pasted text, and translates it into a Markdown file with samaya and AI notices. Use when someone asks for the text, translation or summary of a Rinchen Terdzö (RTZ) empowerment, wang or ritual, by number, title, date or Tsadra link.
---

# Rinchen Terdzö Empowerment Text

Sister of `rtz-empowerment-list`. The schedule and the text links come from the Vajrayana Foundation Companion; the Tibetan texts are in the Tsadra Foundation catalogue. The Tsadra site blocks automated downloads, so the Tibetan comes only through the person's browser: Claude in Chrome, or text the person copies and pastes.

## Before Starting

These texts are for practitioners who received the empowerment. If the person has not said so, ask once, in one line, whether they received it. If they did not, give only the title, date and links from step 1, and say that the translation is for those who received the empowerment.

## Steps

1. **Find the empowerment and its link.** With code execution, from this skill's folder:

   ```
   python3 scripts/find_empowerment.py "<number, YYYY-MM-DD, today, Tsadra code or link, or title words>"
   ```

   Add `--timezone <IANA zone>` when the person names their zone for "today". Exit codes:
   - **0**: matches printed. With several, show them briefly and ask which one.
   - **1, no match**: titles are English translations, so a Tibetan name in phonetics may not match. Try other words or the Tibetan title, or ask for the number from the Tracker.
   - **2, BLOCKED**: code execution cannot reach `rctd-companion.vajrayana.org`. Tell the person they can allow that domain in their Claude settings; meanwhile, ask them for the Tsadra link of the "Related Ritual Text" in the Empowerment Tracker (https://rctd-companion.vajrayana.org/empowerment-tracker) and go on.
   - **3, DATA**: the Companion changed its files. Report the printed reason, ask for the Tsadra link from the Tracker, and go on.

   An empowerment with no ritual text in the Companion has nothing to translate: say so and stop. When it lists 2 or more texts, ask which one, or take them one at a time.

2. **Get the Tibetan text.** Never download a Tsadra page with code, web fetch, web search, a cache or a mirror, and never work around its protection. Web search returns only a summary, not the text.
   - **Claude in Chrome available** (browser tools that act in the person's own Chrome): open the link in a new tab and read the whole page text. If the page asks for a human check, ask the person to complete it in their Chrome, then read again. If Chrome or the extension does not respond, switch to pasting.
   - **Otherwise**: give the person the link and ask them to open it, select everything from the title at the top to the end of the Tibetan text, copy, and paste it into the chat.

3. **Check the page.** Save the page text to a file and run:

   ```
   python3 scripts/check_page.py <page file> --expect <code from step 1>
   ```

   - **0, OK**: the code matches. Note the Volume and "Text #" it printed.
   - **1, CONFIRM**: show the person what differs (code, or more than one Text #) and ask before translating. In a few volumes the code in the address differs from the Text # in the volume; the code from the Companion is the reference.
   - **4, NO TIBETAN**: the page is empty or has only a scanned PDF. Say there is nothing to translate yet and stop.

   Also compare the title at the top of the page with the empowerment's title: a ritual text may have a longer title, but the deity or cycle should agree. If it does not, say so and ask.

4. **Translate** with the instructions in `references/translation-prompt.md`, the same as the primer of github.com/eltonmelo21/rtz. Translate the whole text, in the original order, without filling in passages or guessing names and numbers. English by default; for another language, make the English from the Tibetan first, then translate the English, and say so in the file.

5. **Write the Markdown file** from `assets/translation-template.md`, named `rtz-<number>-<code>-<language code>.md`, such as `rtz-196-Terdzo-NA-036-en.md`. Keep both notices at the top. For a long text, write the file section by section, and tell the person when it continues in a next reply. Deliver the file, and in the reply give in a few lines: the empowerment, the code and Text #, whether the check passed, and how many readings are marked unsure.

6. **Offer other formats.** After the Markdown file, ask once whether the person would like the translation also as a PDF, a Word document or a Google Doc. If they choose one, make it from the same Markdown with the tools available in this session: the same content and order, both notices at the top, and the Tibetan in the "unsure" list shown correctly. Keep it plain and readable, and do not shorten or rewrite the translation.
   - **Google Doc**: create it in the person's Google Drive only when a Google Drive or Google Docs connector is connected in this session. Otherwise, make a Word document and tell the person that Google Docs opens it: upload it to Google Drive and open it with Google Docs.
   - If the person does not answer or says no, stop there.

When something does not work (a script exit code other than 0, or Chrome not responding), explain in plain, calm words what happened and what the person can do next. Do not show the codes or words in capitals from the scripts.

## For Practitioners

Translations are a first draft to read with care. For questions of meaning and practice, ask your Lama.
