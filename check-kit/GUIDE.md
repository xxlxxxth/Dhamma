# Job: copy two Burmese textbooks page by page, exactly as printed

You are helping a free study app for Buddhist exam students (ages 40–60, Myanmar). Their app quotes the textbooks, and some quotes turned out to differ slightly from the printed words. To fix that, we need an **independent, exact copy of each book page**, made by someone who has never seen the app. That is you.

This is a long job. Work through it on your own without asking the person anything. They are not technical; they will only type "continue" (or "ဆက်လုပ်ပါ") when you stop.

## Files you were given

- `ba_book.pdf` — B.A Part (1) textbook (Milinda Pañha), 513 PDF pages
- `l3_book.pdf` — Diploma Level (3) textbook, 210 PDF pages
- `render.py`, `pages.json`, this `GUIDE.md`

If the PDFs have different names, rename them to `ba_book.pdf` / `l3_book.pdf` next to `render.py`. (The person may attach the two PDFs separately from the kit zip; unzip the kit and put everything in one working folder.)

**Do not look for, open or use any other material about these books** (no web search, no other files). Copy only from the page images.

## The rules for copying (the most important part)

1. Copy **exactly what is printed**: every letter, stacked consonant (္), asat (်), dot below (့), visarga (း), anusvara (ံ), punctuation (။ ၊), quote marks (“ ” ‘ ’), dashes (– — -), brackets, numbers (keep Myanmar digits as printed), Latin words. Keep the spaces between words as printed.
2. **Never correct anything.** If you think the book has a typo, or you know a more usual spelling of a Pali phrase, copy the page anyway. Copy the page, not your knowledge. Familiar phrases are exactly where mistakes happen: when a line looks familiar, read it letter by letter.
3. If a character is genuinely unclear, zoom (crop the area from the image and enlarge it 2–3× with PIL, then look again). If it is still unclear, write your best reading followed by `[?]`.
4. One printed line = one line of text. The two halves of a page overlap by a few lines in the middle; write those lines only once.
5. Bold text: just the letters, no markup.
6. Skip the running header (book title / author name) but **do record the printed page number** (see output format).

## How to work

1. Read `pages.json`. It is a list of pages in priority order, each with a `batch` number, a `book` (`ba` or `l3`) and a `pdf` page number.
2. Find where you left off: a page is done if `out/<book>_<pdf page, 3 digits>.txt` exists and its last line is `END`. Skip done pages.
3. For each page, in order:
   - `python3 render.py <book> <pdf>` → makes `img/<book>_<NNN>_a.png` (top half) and `_b.png` (bottom half).
   - Look at both halves (zoom where needed) and write `out/<book>_<NNN>.txt` in this format:
     ```
     PRINTED PAGE: <the page number printed on the page, in Myanmar digits as printed, or NONE>
     <line 1 of the page text>
     <line 2>
     ...
     END
     ```
   - Delete that page's two images afterwards to save space.
4. After **every completed batch** (20 pages), make/refresh one zip of everything done so far: `transcripts_upto_batchNN.zip` containing the whole `out/` folder, and give it to the person as a downloadable file. Tell them in one short Burmese sentence: "ဒီဖိုင်ကို ပို့ပေးပါ" (please send this file on).
5. Keep going batch after batch until you run out of room for this session. When you must stop, first finish (or cleanly discard) the page you are on, refresh the zip, give it to the person, and tell them in Burmese: "နောက်တစ်ခါ ဒီ chat ထဲမှာပဲ 'ဆက်လုပ်ပါ' လို့ ရိုက်ပေးပါ" (next time, type "continue" in this same chat).

## Quality over speed

A wrong letter is worse than a slow page. But do not over-zoom clear text: read each half carefully once, and zoom only on spots that are genuinely small or unclear (stacked Pali consonants, dots and small marks, digits).

## Do not

- Do not summarise, translate, or explain the text.
- Do not skip lines because they look unimportant.
- Do not upload the books or the transcripts anywhere public. The zip goes only to the person.
