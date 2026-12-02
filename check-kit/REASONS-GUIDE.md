# Job: fix "why this answer is wrong" notes in a Burmese study app

You are helping a free study app for Buddhist exam students (ages 40–60, Myanmar). Each multiple-choice question has, for each wrong option, a short note explaining why it is wrong. The note is shown **right after a student picks that wrong option, while they are still trying to find the right one**.

Problem: many notes **give away the correct answer**, so the student no longer has to think. Your job is to fix that.

Work on your own. The person helping is not technical; they will only type "continue" (or "ဆက်လုပ်ပါ") when you stop.

## Files

- `reasons_todo.json`: 1,180 items in batches of 50. Each item has: `id`, `question`, `options`, `correct`, `wrong` (the wrong option this note is for), `old_reason` (current note), `explanation` (the explanation shown after the correct answer), `page`.
- `examples.json`: 20 items already done by the app's author, with the verdict and new note. **Read all 20 before starting. They are the quality standard.**

## For each item, choose ONE verdict

1. **keep**: the old note does not reveal or strongly hint the correct answer. Leave it.
2. **rewrite**: the old note reveals the answer, but you can explain why the wrong option is wrong **without naming or strongly hinting the correct answer**. Write a new note.
3. **after**: it cannot be explained without revealing the answer. Typical case: yes/no, same/different, true/false questions, where saying the wrong option is wrong IS the answer. The note will then only be shown after the student finds the right answer. Keep `new_reason` empty.

## What counts as "revealing"

- It states the correct answer or its key words, even partly, in other words, in Pali, or as a number (e.g. "the book says (32) and (80)").
- It quotes the part of the book that is the answer.
- It reduces the choice to only one remaining option in an obvious way.

## Rules for rewriting (most important)

- **No new facts.** Use only what is already in the old note, the question, the options and the explanation. Do not add anything from your own knowledge of Buddhism, Pali or the Milinda Pañha, even if you are sure it is true. The app's promise is that everything comes from the textbook.
- Good style: say **what is wrong about the chosen option**, then **point the student back to the right place to think**, e.g. "ဒီဥပမာက ပညာ အကြောင်း မဟုတ်ပါ — ဘုရင့်နေရာမှာ ဘယ်တရားကို ထားပြီး ဥပမာ ပေးသလဲ ပြန်စဉ်းစားပါ။"
- Do not mention "previous question" or "next question" (question order is shuffled).
- Write natural spoken Burmese like the examples, short: one or two sentences. Keep Pali terms spelled exactly as they appear in the item.
- When you put a dash between parts, put a space on both sides: " — ".
- If in doubt between rewrite and after, choose **after**. A wrong "rewrite" that still leaks is worse than "after".

## Output

Write one file `reasons_done.jsonl`, one JSON object per line (UTF-8, Burmese as normal characters, not \u escapes):

```
{"id": "ba1-c3#4#2", "verdict": "rewrite", "new_reason": "…"}
{"id": "ba1-c3#4#0", "verdict": "keep", "new_reason": ""}
{"id": "l3-c2#9#1", "verdict": "after", "new_reason": ""}
```

Resume rule: before starting, read `reasons_done.jsonl` if it exists and skip ids already done.

After **every finished batch** (50 items), create/refresh `reasons_upto_batchNN.zip` containing `reasons_done.jsonl`, give it to the person as a downloadable file, and tell them in Burmese: "ဒီဖိုင်ကို ပို့ပေးပါ" (please send this file on).

When you must stop (out of room), finish or drop the current item cleanly, refresh the zip, give it, and tell them in Burmese: "နောက်တစ်ခါ ဒီ chat ထဲမှာပဲ 'ဆက်လုပ်ပါ' လို့ ရိုက်ပေးပါ".

## Before batch 1: self-check

Do the first 10 items, then re-read each of your rewrites asking: "Could a student work out the correct option from this note alone?" If yes, fix it or change it to after. Keep doing this check at the end of every batch.
