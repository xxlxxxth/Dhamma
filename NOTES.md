# ဓမ္မ လေ့ကျင့်ခန်း — project notes

Free practice site for Suta Dhamma exams (Pyinnya Bhumi University), for older students.
Live through Vercel from the `main` branch. `index.html` is generated — edit `src/` and rebuild.


## RULE ZERO — textbook only, never memory (learned 1 Dec 2026)
- The site promises every question is checked against the textbook. Outside knowledge is NOT allowed,
  even when it is genuine (e.g. p.134 book prints "ယထာဘူတံ ဇာနာတိ ပဿတိ"; I had written the familiar
  sutta form "ပဇာနာတိ" from memory). The ONLY correct form is the one printed on the page.
- Familiar phrases are the danger zone (Pali especially): that is when I stop reading and start remembering.
- Every quoted word (Burmese or Pali) must be copied from a ZOOMED crop (200 dpi+), letter by letter.
  Never type a quote first and "confirm" it afterwards — copy from the page.
- CHECKING MUST USE A DIFFERENT METHOD (user's subtraction rule): re-reading the page while looking at my
  own text is NOT a check — same path, same bias. Real check = transcribe the zoomed crop BLIND (by a reader
  that has never seen my text, e.g. a fresh helper agent), then compare the two strings with CODE
  (character diff), not by eye. Any difference → zoom on that exact spot and settle it from the page.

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
- B.A Part 2 (pp. 21–46, 15 q) and Part 3 (pp. 46–75, 18 q), Part 4 (pp. 76–102, 19 q), Part 5 (pp. 103–127, 17 q), Part 6 (pp. 128–154, 18 q), Part 7 (pp. 155–172, 15 q), Part 8 (pp. 173–193, 15 q), Part 9 (pp. 194–214, 15 q), Part 10 (pp. 215–231, 14 q), Part 11 (pp. 232–242, 10 q), Part 12 (pp. 243–260, 13 q), Part 13 (pp. 261–275, 9 q), Part 14 (pp. 276–291, 12 q), Part 15 (pp. 292–305, 12 q) done. 90 flashcards. Part 16 (pp. 306–319, 18 q, reasons) done. Part 17 (pp. 322–341, 19 q) done; exam Q8 answered (pp. 337–339). From p.322 on PDF = book + 7. Part 18 (pp. 342–360, 17 q) done. Part 19 (pp. 361–374, 13 q) done; exam Q9 answered. Part 20 (pp. 375–395, 14 q) done. Part 21 (pp. 396–410, 11 q) done. Part 22 (pp. 411–425, 11 q) done. Part 23 (pp. 426–440, 11 q) done. Part 24 (pp. 441–456, 13 q) done. Part 25 (pp. 457–470, 10 q) done; exam Q10 answered — all 10 old exam questions answered. Parts 26 (pp. 471–485) and 27 (pp. 486–503, book end) done, 10 q each. B.A COMPLETE: 27 parts, 373 questions, 158 cards. PDF 488–491 has a duplicated page pair (481–482). NOTE: from p. 132 on, PDF page = book page + 8.
- Diploma Level (3): COMPLETE — Ch 1 (20 q), Ch 2 (21 q), Ch 3 (22 q, 5 lessons), Ch 4 Ratana Sutta pp. 101–174 (26 q), Ch 5 Ānanda pp. 175–209 (19 q). 58 flashcards.
  Lessons are a trial on L3 Ch 3 and B.A Part 1 — waiting for user feedback before adding to other chapters.
- Level 3 old exam 1385 (17-12-2023): all 10 answers done.
- Diploma Level (1): two old exam papers received, not started.

## Reference books (local only, NOT in the repo — copyrighted)
The founder's Abhidhamma books were provided: Fundamental Abhidhamma Part I (English, text layer, 247 pp.),
and three Burmese Abhidhamma booklets (one in legacy Win-Innwa font encoding, two scanned).
Ask the user to re-upload if a new session needs them. Use for labelled Abhidhamma connections in answers.

## Usage tip
Read scanned pages four to an image (pdftoppm -r 115, 2×2 grid) — still legible, half the cost.

## Services
- Mistake reports: Web3Forms (key in template.html, `REPORT_KEY`), arrive by email.
- Theme: dark by default, light/dark switch; maroon and gold; lotus icon (gold on maroon).

## Old phones (iPhone 8 / X, Messenger in-app browser)
- build.py converts the main script with esbuild to Safari 11 (iOS 11). Don't add destructuring
  (`const {a} = x`, `[a,b] = [b,a]`) — esbuild can't convert it for old Safari; use plain variables.
- A tiny first script catches any error, shows a Burmese message instead of a blank page,
  and emails the error + phone model through Web3Forms (subject "Dhamma site error (auto)").
  It also reports if the page is still blank after 8 seconds.
- iOS 26 share sheet shows Copy / Bookmarks / Reading List / "View More" — "Add to Home Screen"
  is inside View More. The guide (step 2) and the install banner explain this.
- Main script runs inside (function(){ 'use strict'; ... })() so no global names leak
  (Messenger's in-app browser injects its own scripts). Tests use window.__dq.lesson/help/level/home.
- Decisions (1 Dec): exam date Diploma 3 + B.A 1 = 13 Dec 2026 (other levels differ, not given yet).
  Week display = dates row (option ခ) + text line "this week N days" and total answered (option ဂ).
  Encouraging messages: show the three at random. No install pop-up on opening.
  Share: "share the app" button at bottom of home; small "ask a friend" button after a correct answer.
  Explain-it and your-own-life: short "why" box first; no typing; voice note optional, with
  "this phone/browser can't record" message when MediaRecorder/getUserMedia is missing.

## Study features (built 1 Dec 2026) — code block "STUDY FEATURES" in template.html
- Daily practice per level: due reviews first, then new; count = unmastered ÷ days to examDate (5–25), else 10.
  Fixed for the day (store today_<level>). Spaced boxes 0,1,3,7,14,30 days (store srs_<level>).
  "Ready" = box ≥ 2 = right on first try on two different days. Ready bars on chapter cards.
- Why-testing screen shown once before the first daily practice.
- ⏳ countdown: asked once (cd null/true/false), switch in the top bar on every page. examDate in data.json per level.
- Week row (dates + this-week count + total answered + random encouragement) on home, only after first answer.
- Share app (home, bottom) and "ask a friend" (after a correct answer) → navigator.share, else copy.
  Shared link #q=<chapterId>.<index> opens that single question.
- Explain-it on old exam questions: why box → optional voice note → tick answer lines → score saved (exm_...).
- Own-life reflection step in every lesson after reading (think / optional voice / skip; no typing).
- Voice: checks MediaRecorder + getUserMedia; otherwise a "this phone can't record" message (+ in-app hint).
- Messenger/Viber: if the page fails or stays blank (3 s in-app), the early script shows "⋯ → Open in Safari/Chrome".
- Updates for home-screen users: build.py stamps a build id (<!--build:...--> + const BUILD).
  When the app returns to the screen (visibilitychange/pageshow, max once a minute) it fetches the page;
  if the id changed it reloads at once on home/level pages, otherwise shows a bar "tap to reopen".
- B.A old exam ba1-x1388 (Batch 4, 28-6-2026): Q1–Q7 answered (Parts 1, 2, 5–6, 8, 11–12, 13, 16 pp. 311–314).
  Q8 (citta/cetasika can't be separated — Nāgasena & Buddhaghosa similes), Q9 (who can attain nibbāna;
  knowing its happiness before attaining), Q10 (dukkha that can't be removed; aim) are pending — answer them
  when writing Parts 16+.
- Countdown card: "စာမေးပွဲနေ့ ရောက်ရန် / N ရက် / လိုပါသည်" + date line + a random encouraging line (ENC:
  everyday lines + verified book lines with page). Day before / exam day have fixed lines.
- Recap (end of any quiz) shows an encouraging line matched to the result (all right / ≥50% / <50%).
- Week card's missed-day message shows only if yesterday was skipped.
- Sharing (phones/tablets): first tap shows a chooser — "I know how — share" / "show me with pictures" / cancel.
  The guide (overlay, so a quiz isn't lost) has iPhone or Android pictures + the paste fallback.
  After "I know how" once (share_known), shares go straight to the phone's Share menu. Computers skip it.
- iPhone in-app step now reads like Android: "ညာဘက်အပေါ် (သို့) ညာဘက်အောက်က ⋯ ..." with a top-right picture.
- Share v2: buttons read "📤 မျှဝေမည် (မျှဝေနည်း သိပြီးသား)" and guide's bottom "📤 မျှဝေမည်" (matches picture).
  No paste instructions. If the phone has no Share menu (e.g. Android Messenger/Viber in-app), our own box:
  Messenger (fb-messenger://share?link=) / Viber (viber://forward?text=) / Copy (last resort) / cancel.
  Guide step 2 shows that box instead of the phone's Share list. NOT yet tested on a real phone.
- Removed the 'connect to your life' (reflect) lesson step: didn't fit fact/history lessons. Lesson = read → checks → game.
- Encouragement wording updated (user + Gemini review). Line 7 now uses p.113 words; line 9 uses p.200 'အမှတ်တမဲ့ မနေရဘူး' (မမေ့မလျော့ခြင်း is NOT on the page). Rule: words in quote marks = book's exact words.
- WRONG-ANSWER REWORK (user request): B.A Parts 1–15 wrong options rewritten — same length/shape, drawn from the book
  (other views/similes/swapped pairs), no silly options. Optional q.w = {optionIndex: reason} shown as
  "✗ ဒီအဖြေ ဘာကြောင့် မှားလဲ" when picked. Reasons must never say "previous/next question" (order is shuffled).
  Done with reasons: B.A Parts 7–15. L3 c1–c5 flagged questions rewritten with reasons. Reasons now on all rewritten questions (B.A 1–15, L3 1–5). Non-flagged questions reviewed: 7 weak ones fixed; the rest are same-category (numbers, names, lists) and fine.
  Tool: /home/claude/fix/dump.py <chapterId> | count ; apply.py patch.json ([text, why] pairs).

## Lotus wisdom (planned, approved design — not built yet)
- Home lotus: first visits show pulsing gold ring + "ကြာပွင့်ကို နှိပ်ကြည့်ပါ"; gone after first tap (stop after a few visits if never tapped).
- Tap: lotus closes → re-blooms → new saying card fades in; shuffle deck, no repeats until all seen.
- Sayings from ALL levels for everyone (user: "wisdom is still wisdom"), label each:
  "— B.A Part (1) · မိလိန္ဒပဉှာ · စာမျက်နှာ N" / "— Diploma Level (3) · စာမျက်နှာ N".
- Rules: only textbook words, exact as printed, whole sentences only (no "…" joins/merges),
  stands alone without story context (no king's questions, half-similes, long lists),
  1–2 sentences max, speaker only if book states it, page checked twice (pick + later letter-by-letter),
  unreadable = dropped, balance across levels, user approves list (file) before going live.
- Later (when user has usage): add all levels + basic Abhidhamma books (keep those PDFs OUT of the repo; only short cited quotes in app).
- Also: relabel existing encouragement sources "Diploma (၃)" → "Diploma Level (၃)".

## RULE ONE — prove the method small before going big (learned 1 Dec 2026)
- Before any large job (many questions, many pages, any batch), first ask: "how could this method be wrong,
  and how would I know?" Design the independent check FIRST, not after.
- Pilot on a small sample (~10–20 items) WITH the independent check, count the errors, show the user the
  error rate, and only then scale up. A flaw found at item 20 is cheap; found at item 400 it costs everything.
- Tell the user about uncertainty in the method up front, not after the work is done.

## Blind page-copy kit (helper/friend sessions) — 1 Dec 2026
- check-kit/ (also /home/claude/dhamma-check-kit.zip): GUIDE.md + render.py + pages.json (722 PDF pages, priority order,
  batches of 20; first ~28 batches = every page any quote points to). Friend's claude.ai chat = naturally blind reader.
- Output: out/<book>_<pdfNNN>.txt with "PRINTED PAGE:" first line and END last line; user forwards transcripts_upto_batchNN.zip.
- On receipt: unzip to /home/claude/transcripts/, map by PRINTED PAGE (do not trust offset table: B.A skips a number near p.128),
  then compare every quote in data.json with code (cmp.py approach), zoom only on differences, fix, commit.
- Transcripts are book text: NEVER commit them to the public repo.
- Pilot result: 25 items, 3 real wording slips + 1 dash style (≈1 in 10; 2 in 10 among question quotes).

## Past exams added 1 Dec 2026 (questions only, answers pending)
- ba1-x1387 (30-11-2025), ba1-x1386b (22-12-2024), ba1-x1386a (2-7-2024). Question text = blind copy of user's photos
  (/home/claude/exq), compared by code with my copy; blind reader was right on every real difference (I dropped ၊ after ၍,
  missed ှ in လျှော့, and "normalised" the paper's Pali "ကောဋ္ဋိ နု" — the paper prints it so; copied as printed).
- ch set only where certain; fill ch/pg/answers FROM FRIEND'S TRANSCRIPTS (text search), not from memory.

## L3 practice paper (6) added 2 Dec 2026 (l3-p6)
- Source: a user's public post (#drphyokyawaung), questions verbatim. Answers only where page-checked:
  Q1 (pp.3–11) and Q3 (pp.35–36, 52–54). Q2,4–10 pending (fill from friend's transcripts).
- Post checked vs book: Q1,Q3,Q4,Q5,Q6(first half),Q8 core correct; outside additions found:
  "အဟောသိကံ" (Q3), "ဈာန်မဖြစ်နိုင်" for dead person (Q6), Q1 commentary. Pali: book "မဂ္ဂီယတီတိ" (post "မဂ္ဂီယတေတိ"),
  book "နိက္ခမ္မေ" (post "နိက္ခမေ"). Unverified: app glossary "ခီဏံ ပုရာဏံ နဝ" vs post "နဝံ" — check p.161–168.
- Post reuses our glossary wording in places → our errors can spread; blind check matters.

## Wrong-answer reasons (2 Dec 2026)
- Live: all reasons shown only AFTER the correct answer (wrongList), because ~90% leaked the answer.
- Pilot of 20 (wis/pilot20_done.json): 2 keep, 13 rewrite ("point back to the book" style, no new facts), 5 after (yes/no type).
- Friend job: dhamma-reasons-kit.zip (REASONS-GUIDE.md + examples.json + reasons_todo.json, 1180 items, 24 batches of 50).
  Returns reasons_done.jsonl {id, verdict keep|rewrite|after, new_reason}. On receipt: spot-check a sample for leaks & new facts,
  then add per-question field (e.g. Q.wa = indices shown only after) and show keep/rewrite reasons immediately again.
- 2 Dec: friend's reasons job merged. Q.wh = immediate hint (688 rewrites incl. pilot), shown on wrong pick (hintFor).
  Q.w = original full reasons, listed after the correct answer (wrongList). Spot-check: rewrites clean;
  "keep" verdicts ~1 in 5 leaked → treated as after (no wh). Optional later: stricter re-pass on the 256 keeps.
  Friend's raw output kept at /home/claude/wis/reasons_done_friend.jsonl (not in repo).

## Answer-length rule (Dec 2026)
- The correct option must not give itself away by being longer/more detailed. Put reasoning in `e`, not in the option.
- 87 B.A options trimmed (cuts of my own wording only; book quotes kept exact or quote marks dropped). Log: /home/claude/lenfix/applied_log.json
- build.py prints the "correct is longest" share and warns on any option ≥1.6× the longest wrong one.
- Still to do (step 2): correct is the longest in 66% of questions. Fill out thin wrong options ONLY with views the book itself raises and rejects (page-check each). LEN_OK in build.py lists 3 with one-word wrong options.
- USER RULE (Dec 2026): wrong options must ALSO come from textbooks only. Allowed sources: the level's own book, lower-level books (e.g. Diploma 1–3 for B.A), and basic Abhidhamma — but only books I have actually been given and read. Not yet given: Diploma L1, L2, basic Abhidhamma. Step-2 sample for ba1-c27#5 NOT applied (option "မျက်လုံး ကိုယ်တိုင် မြင်တယ်" has no book source yet).

## Update badges (Dec 2026)
- build.py stamps each question (Q.h), chapter (C.v), exam paper (X.v); spacing/dash-only edits don't change stamps.
- Phone stores 'seen' {c,x,q}. First visit records everything (no badges). Chapter studied + stamp changed → orange "ပြင်ဆင်ချက် ရှိပါတယ်" badge until opened; new chapter/paper → blue "အသစ်". Changed question → "ပြင်ဆင်ထား" tag until answered correctly; added question in a known chapter → "မေးခွန်းအသစ်". Home tile shows count.
- NOTE: inserting a question in the middle shifts indices (qkey = cid.index) → following questions show as changed. Prefer appending.

## Ideas for later (from a user's FB post on how her mother studies, Dec 2026)
- Backward revision plan: one chapter per day from last to first, ending the day before the exam. Only once a level has ALL chapters (user: not yet).
- First-syllable list recall (e.g. မော·ဓေါ·ဒု…) for the book's numbered lists — book-only content.
- Pali spelling: build the word from its own syllable tiles (no invented misspellings).

## Progress carry-over (Dec 2026)
- packState()/importFromURL(): all dq_ keys, deflate+base64url, in '#p=' (iOS x-safari link) or '?p=' (Android intent). Each snapshot id imported once; import only if it has MORE progress (progOf). Lands on install guide.
- iPhone Home Screen app has its own empty storage. Trick: while the install guide is open in Safari, the address carries '#p=<snapshot>' so the web clip may keep it. UNTESTED on a real iPhone — ask user to test.

## Exam answers (9 Dec 2026)
- ba1-x1387 (2025 Nov): all 10 answered from book pages; Pali quotes blind-checked (crops in /home/claude/ans/blind, all matched). warn on Q2, Q4, Q5, Q6, Q7, Q10 where the book doesn't state the answer word for word.
- ba1-x1386b (2024 Dec): all 10 answered (pp. 12–317); Pali quotes blind-checked (blind2), unverified Pali left out.
- Exam papers that gain answers show a blue "new answers" badge (seen.xa = answered count).
- ba1-x1386a (2024 Jun): all 10 answered (pp. 1–366). B.A Part 1 old papers now COMPLETE (40/40).
- l3-p6: Q2,4–10 answered 9 Dec from book pages + verified data items; warn where the unofficial question goes beyond the book. ALL old papers now answered.

## Independent audit + transcript check (9 Dec 2026)
- 4 fresh agents re-read the book pages for all 38 new exam answers (/home/claude/audit/*.out.json): 5 issues, all fixed
  (wheat not barley p.94; Q9 quote wording p.299; circle "with a stick" p.240; x1387 Q10 commentators' answer not in book → reworded + warn;
  L3 p.97 "ဗလဝ ဝိပဿနာ" not "အနိမိတ္တ"; p.142 "အဋ္ဌမ'မာဒိယန္တိ" sandhi form) — the last two also fixed in existing questions/cards.
- Friend transcript checker: /home/claude/tools/tcheck.py <zip|out-dir> → lists quotes that don't match transcribed pages.
  On tr1 (20 pages) it found 2 real quote errors (p.113 ယုံကြည်ချက်နဲ့မှ; p.36 Nagasena-name quote), fixed after page check.
- Abhidhamma source decision (user, 9 Dec): the English "Fundamental Abhidhamma Part I" is the main/fullest book; the Burmese
  booklets cover only some topics. Files are no longer on disk (/home/claude/abhi empty) — ask user to re-upload after the exam.

## Diploma lessons (9 Dec 2026) — user feedback: the L3 c3 lesson trial was "really good", add to all chapters
- L3 c1, c2, c4, c5: 4 lessons each (16 new; L3 now 21 lessons). Built by /home/claude/les/l3.py from facts already
  page-checked in questions/cards/audited answers; checks = copies of existing book-based questions (wrong options from the book).
- New badge "သင်ခန်းစာ အသစ်များ" (state 'lsn'): seen.cl = lesson count per chapter; OLD_LES = chapters that had lessons before.
- Next: B.A lessons (26 chapters) after the exam. Planned features (after exam, user-approved direction): လက္ခဏာ ဇယား (tap-to-reveal),
  ကွာခြားချက် Vs cards (heading separate from meaning), ဘယ်နှခု? list drill with branch diagram — all in "ကတ် / စမ်းသပ်" tab + inside lessons + as MCQs.
  Source of topic ideas: an old student's B.A notes (photos 9 Dec) — topics only; every fact from the textbook (some of his similes differ from the book).

## STANDING RULE — recheck every time, without being asked (user, 9 Dec 2026)
After producing any content, run an independent recheck straight away (a different method or a fresh agent that did not see
the drafting), fix what it finds on the printed page, and only then call it done. Where it applies:
1. Exam question text (new papers): blind transcription by a fresh agent + code diff vs my transcription.
2. Exam model answers: fresh agents re-read the cited book pages and check every fact, quote and page number (as in /home/claude/audit).
3. Quotes (Pali or Burmese in quote marks): exact-match check vs page (tcheck.py on friend transcripts, or zoomed 200-dpi crop).
4. New MCQs and lesson cards / checks: fresh agent checks correct option + page; wrong options must come from the book.
5. Lists / Vs cards / traits: item count, order and spelling vs page.
6. Page numbers (book page vs PDF page offsets) on everything.
7. App changes: t21.py + Playwright screenshot before every push.
Report findings + fixes to the user in one line each.
- 10 Dec: r.py / r3.py cache bug — they cached renders as /tmp/L_<p>.png and /tmp/r_<p>.png, and other tools overwrote those,
  so a render could show the WRONG page. Cache now in /home/claude/ans/cache_l3 and cache_ba. Always check the printed page header.
- 10 Dec (user): when unsure about the user's meaning (e.g. which paper is "unofficial"), ASK instead of assuming.
- 10 Dec: animations/transitions only where most phones handle them; LITE flag (reduced motion / ≤2 GB RAM / ≤2 cores) turns them off.
- data.json is now the source for lists (les/lists.py is outdated: do NOT rerun it).
- B.A page offset: book p.131 = PDF 139 (offset +8 already from p.131; r.py's +9 is right only up to p.130).
- B.A r.py offset also wrong near p.490 (off by 2). Always trust the printed header.
