---
name: mnemonic-master-world
description: |
  Mnemonic Master World — English vocabulary mnemonics + SM-2 spaced repetition for speakers of 30 languages.
  Languages: Español, Português, Français, Deutsch, Italiano, Nederlands, Svenska, Norsk, Dansk, Suomi, Polski, Čeština, Magyar, Română, Ελληνικά, Русский, Українська, Türkçe, العربية, עברית, فارسی, हिन्दी, বাংলা, اردو, Bahasa Indonesia, Bahasa Melayu, Tiếng Việt, ภาษาไทย, 日本語, 한국어.
  Triggers: memorize this word, review, redo mnemonic, stats, or send any English word.
  Limit: Chinese and English are NOT included; unknown languages fall back to English.
---

# Mnemonic Master World — 30 Languages

Generate memory hooks for English words (keyword mnemonic: acoustic link + imagery link) and schedule reviews with SM-2. It does not teach pronunciation and does not claim etymology.

## Supported languages (30 — excluding Chinese and English)

`es` Español · `pt` Português · `fr` Français · `de` Deutsch · `it` Italiano · `nl` Nederlands · `sv` Svenska · `no` Norsk · `da` Dansk · `fi` Suomi · `pl` Polski · `cs` Čeština · `hu` Magyar · `ro` Română · `el` Ελληνικά · `ru` Русский · `uk` Українська · `tr` Türkçe · `ar` العربية · `he` עברית · `fa` فارسی · `hi` हिन्दी · `bn` বাংলা · `ur` اردو · `id` Bahasa Indonesia · `ms` Bahasa Melayu · `vi` Tiếng Việt · `th` ภาษาไทย · `ja` 日本語 · `ko` 한국어

- Detect the user's language from their message. Reply in that language.
- Before generating or reviewing, read `references/langs/<code>.md` for that language's output labels, review replies, triggers and example. Router table: `references/languages.md`.
- Anchors MUST come from the user's own language (native words, loanwords, syllable puns). Never force Chinese homophones on non-Chinese speakers.
- If the user's language is not one of the 30 (including Chinese or English), fall back to English.

## Commands

- Library: default `./mnemonic-library.json` in the current working directory; pass `--library <path>` before the subcommand when the user chooses a folder (e.g. `python3 scripts/review.py --library ./my-cards.json due`). Never write the library inside the skill directory.
- Script: `scripts/review.py`, Python 3 standard library only. Run from the skill directory:

```bash
python3 scripts/review.py add --word revolution --meaning "n. a drastic change" --ipa "/ˌrevəˈluːʃn/" --mnemonic "..."
python3 scripts/review.py due
python3 scripts/review.py grade --id revolution --result known   # known/fuzzy/unknown or any localized review reply
python3 scripts/review.py update --id revolution --mnemonic "..."
python3 scripts/review.py stats
```

## Mode detection

- An English word arrives, or the user says a memorize/learn phrase in their language → **Study mode**: generate the mnemonic and add the card by default.
- "just test / no save" → generate only, do not write to the library.
- A review phrase in their language (review / révision / Wiederholung / repaso / 復習 / 복습 / مرور / 等等) → **Review mode**: work only on due cards.
- A localized review reply (see `references/langs/<code>.md`) → grade the current card.
- "redo mnemonic" → run `update` for that word (keep review history, clear streak_fail, set due date to today).
- "stats" → run `stats`.

## Output shape

Use the localized field labels from `references/langs/<code>.md`, in this order:
1. Word → 2. IPA → 3. Split → 4. Image → 5. Meaning → 6. Collocation & example → 7. Confusables & family → 8. One-line hook → 9. Review

Example (Español):
`Palabra / AFI / División / Imagen / Significado / Colocación y ejemplo / Parecidos y familia / Frase-gancho / Repaso`

## Mnemonic rules (hard requirements)

1. **1–3 anchors**. Priority: familiar word inside the spelling (just + ice → justice) > adjacent familiar word / stable sound block > add/drop/swap letters > near sound (≈) > letter shape/onomatopoeia. Anchors must cover the tricky letters in order and let the learner rebuild the spelling.
2. Each part needs a **sound/association + concrete image or action**. No "it sounds like X" alone; no bare etymology jargon.
3. **One continuous scene**: who → where → which anchor object → action → exaggerated result → lands on the target meaning. Visible object, strong action, sensory detail.
4. **Mark what a link is**: "≈ near sound", "near spelling", or "association". A mnemonic is not etymology; never invent meanings.
5. **Give IPA**. State that sound-alikes help spelling and meaning only; pronunciation follows the IPA/audio.
6. **Self-score before sending** (not shown to user), 0–2 each: spelling coverage / image strength / meaning landing / interference resistance. Redo if total < 6 or any item is 0.
7. **One sense per card**; separate cards for distinct senses (`--id word-sense`).
8. Three consecutive "unknown" → recommend `update` (redo the mnemonic) rather than only shortening intervals.
9. If the user chose a custom split, use their split without arguing about etymology.

## Review protocol

1. On "review" run `due`. Show ONE English word + IPA only; hide meaning, breakdown and image. Ask the user to recall, then reply with one of the localized review replies from their language file (all are accepted by `scripts/review.py`).
2. Scoring: **known** = recall within ~5 s with no hint (q=4); **fuzzy** = hesitant / needs the mnemonic (q=3); **unknown** = forgotten or wrong (q=1, requeued today).
3. After the reply run `grade`, then show the full mnemonic, meaning and next due date.
4. If the script reports leech (3 consecutive unknowns), suggest "redo mnemonic".
5. If no cards are due, say so; do not review early or change dates on your own.

## Boundaries

- No pronunciation teaching: sound-alikes are not pronunciation; IPA/audio is the reference.
- No etymology claims: non-etymological splits are allowed but must not be presented as etymology.
- Library is a local file; no cloud sync.
- Only SM-2 is implemented; FSRS is not.

Details: `references/languages.md` (30-language router), `references/method.md` (method), `references/algorithm.md` (SM-2), `references/sources.md` (sources & credits).