# ဓမ္မ လေ့ကျင့်ခန်း — project notes

Free practice site for Suta Dhamma exams (Pyinnya Bhumi University), for older students.
Live through Vercel from the `main` branch. `index.html` is generated — edit `src/` and rebuild.

## Files
- `src/data.json` — all levels, chapters, questions, glossary (flashcards), old exams
- `src/template.html` — page design and features; `/*DATA*/` is replaced by data.json
- `src/build.py` — `python3 src/build.py` writes `index.html`
- `manifest.webmanifest`, `sw.js`, `icon-*.png` — home-screen app and offline use (bump the cache name in sw.js when these change)

## Question format (data.json)
`{"p": question, "o": [4 options], "a": index of correct option, "e": explanation, "pg": "စာ N", "h": optional hint}`
Glossary item: `[term, meaning, page, chapter]`. Exam question: `{q, ch, a: [answer lines], pg, warn?, tip?, pending?}`.

## Rules we follow
1. Every question, option and explanation comes from a line actually read in the prescribed book, with its page number.
2. Check each question against the scan again after writing it, and report what the check found.
3. Page numbers follow the combined prescribed book (Level 3 book: book page = PDF page − 1; B.A Part 1 Milinda Pañha: book page = PDF page − 9), not the separate dhammadownload booklets.
4. Where the book does not state an exam answer word for word, say so in `warn`.
5. Audience is over 40: large text, simple Burmese, big buttons, no tech jargon.

## Lessons (beginners)
Chapters can have `lessons`: `{t, pages, cards:[[text,page]], checks:[question], game:{type:'tf'|'match'|'order', ...}}`.
tf items: `[statement, true/false, explanation, page]`; match: `pairs:[[left,right]]`; order: `items` in correct order.
Questions with `"k":"think"` are "connect and think" questions (tag ဆက်စပ်စဉ်းစား) — still answered only from the book.

## Progress
- B.A Part (1) မိလိန္ဒပဉှာ: Part 1 (pp. 1–20) done — 14 questions (2 thinking), 4 lessons.
- Diploma Level (3): Ch 1 (pp. 1–33, 20 q), Ch 2 (pp. 34–65, 21 q), Ch 3 (pp. 66–99, 22 q, 5 lessons) done. 36 flashcards.
  Lessons are a trial on L3 Ch 3 and B.A Part 1 — waiting for user feedback before adding to other chapters.
  Next: Ch 4 Ratana Sutta (pp. 100–174, three parts), Ch 5 Ānanda's vipassanā (pp. 175–).
- Level 3 old exam 1385 (17-12-2023): answers Q1–6 done; Q7–8 need Ch 4, Q9–10 need Ch 5.
- Diploma Level (1): two old exam papers received, not started.

## Services
- Mistake reports: Web3Forms (key in template.html, `REPORT_KEY`), arrive by email.
- Theme: dark by default, light/dark switch; maroon and gold; lotus icon (gold on maroon).
