<div align="center">

<img src="assets/banner.svg" alt="Mnemonic Master World — English vocabulary mnemonics for 30 languages" width="100%">

# Mnemonic Master World

> *"Your mother tongue is the sound source. English is the target."*

[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-6366f1.svg)](SKILL.md)
[![Languages](https://img.shields.io/badge/Languages-30-0ea5e9.svg)](#30-languages)
[![Python](https://img.shields.io/badge/Python-3%20stdlib%20only-3776AB.svg)](scripts/review.py)
[![Version](https://img.shields.io/badge/version-0.1.0--beta-f59e0b.svg)](VERSION)

**English vocabulary mnemonics + SM-2 spaced repetition for speakers of 30 languages.**

<br>

Not a Chinese re-skin. Every language gets its own anchor rules, output labels, review replies and example.<br>
Generate a memory hook → schedule the review → redo the mnemonic when a word keeps slipping.

[See it in action](#see-it-in-action) · [30 languages](#30-languages) · [Install](#install) · [How it works](#how-it-works) · [Honest boundaries](#honest-boundaries)

</div>

---

## See it in action

**Español — `memorizar "carpet"`**

```
Palabra                carpet  /ˈkɑːpɪt/
División               carpeta ≈ carpet
Imagen                 Una carpeta gigante tirada en el suelo; la pisas y se convierte en alfombra.
Significado            alfombra; tapete
Colocación y ejemplo   a Persian carpet — una alfombra persa
                       We bought a new carpet for the living room.
Parecidos y familia    carpet → carpets · curtain (cortina) — ¡ojo con la c!
Frase-gancho           La carpeta se volvió alfombra.
Repaso                 Guardado · próxima revisión: 2026-12-21
```

**日本語 — `「ambition」を覚えたい`**

```
単語              ambition  /æmˈbɪʃn/
分割              アン（餡）＋ ビション（びしょびしょ）≈ ambition
イメージ          餡がびしょびしょの肉まんを、誰かが本気で狙っている…
意味              野心、抱負
搭配・例文        burning ambition 燃えるような野心
                  His ambition is to become a doctor.
似ている語・同語族  ambitious adj. 野心的な
一言フック        餡びしょびしょの肉まんを狙う＝野心
復習              保存済み・次回 2026-12-21
```

Then the learner answers in their own language — `lo sé / dudoso / no lo sé`, `gewusst / unsicher / vergessen`, `覚えた / うろ覚え / 忘れた`, `أعرف / غير متأكد / لا أعرف` — and the next review date is scheduled.

Sound-alikes are memory hooks for spelling and meaning, **not** pronunciation and **not** etymology. IPA is the reference.

---

## 30 languages

Chinese and English are intentionally **not** included. If the user's language is not one of these 30, the skill falls back to English.

<details open>
<summary><b>All 30 languages — review replies and starter words</b></summary>

| Language | Code | Review replies (known / fuzzy / unknown) | Starter word |
|---|---|---|---|
| Español | `es` | lo sé / dudoso / no lo sé | carpet |
| Português | `pt` | sei / em dúvida / não sei | carpet |
| Français | `fr` | je sais / flou / oublié | chair |
| Deutsch | `de` | gewusst / unsicher / vergessen | garden |
| Italiano | `it` | lo so / incerto / non lo so | bottle |
| Nederlands | `nl` | weet ik / twijfel / weet ik niet | bridge |
| Svenska | `sv` | jag vet / osäker / jag vet inte | bridge |
| Norsk | `no` | jeg vet / usikker / jeg vet ikke | bridge |
| Dansk | `da` | jeg ved det / usikker / jeg ved det ikke | bridge |
| Suomi | `fi` | tiedän / epävarma / en tiedä | lamp |
| Polski | `pl` | znam / niepewnie / nie znam | bridge |
| Čeština | `cs` | vím / nejistě / nevím | bridge |
| Magyar | `hu` | tudom / bizonytalan / nem tudom | lamp |
| Română | `ro` | știu / nesigur / nu știu | lamp |
| Ελληνικά | `el` | το ξέρω / αβέβαιο / δεν το ξέρω | lamp |
| Русский | `ru` | знаю / сомневаюсь / не знаю | lamp |
| Українська | `uk` | знаю / не впевнений / не знаю | lamp |
| Türkçe | `tr` | biliyorum / emin değilim / bilmiyorum | lamp |
| العربية | `ar` | أعرف / غير متأكد / لا أعرف | lamp |
| עברית | `he` | אני יודע / לא בטוח / אני לא יודע | bus |
| فارسی | `fa` | می‌دانم / مطمئن نیستم / نمی‌دانم | bus |
| हिन्दी | `hi` | आता है / थोड़ा संदेह / नहीं आता | bus |
| বাংলা | `bn` | জানি / নিশ্চিত নই / জানি না | bus |
| اردو | `ur` | آتا ہے / تھوڑا شک / نہیں آتا | bus |
| Bahasa Indonesia | `id` | tahu / ragu / tidak tahu | lamp |
| Bahasa Melayu | `ms` | tahu / tidak pasti / tidak tahu | lamp |
| Tiếng Việt | `vi` | biết / phân vân / không biết | taxi |
| ภาษาไทย | `th` | รู้ / ไม่แน่ใจ / ไม่รู้ | taxi |
| 日本語 | `ja` | 覚えた / うろ覚え / 忘れた | ambition |
| 한국어 | `ko` | 기억남 / 가물가물 / 모름 | ambition |

</details>

Each language has a file in [`references/langs/`](references/langs/) with its anchor guidance, output labels, review replies, triggers and a worked example; [`references/languages.md`](references/languages.md) is the router table.

---

## Install

### Option 1 — one command (recommended)

Requires Node.js (for `npx`):

```bash
npx skills add varesafatcutecow/mnemonic-master-world
```

Or explicitly:

```bash
npx skills add https://github.com/varesafatcutecow/mnemonic-master-world --skill mnemonic-master-world
```

### Option 2 — manual

1. `git clone https://github.com/varesafatcutecow/mnemonic-master-world` or download the repo zip
2. Put the folder into your skills directory (e.g. `~/.claude/skills/mnemonic-master-world`, `.codex/skills/mnemonic-master-world`)
3. Keep `SKILL.md` at the folder root

Requirements: **Python 3** only (standard library, no third-party dependencies).

---

## Use it

After installing, just talk to your agent in your language:

```
> memorizar "carpet"        (Español)
> „garden“ merken           (Deutsch)
> 「ambition」を覚えたい      (日本語)
> احفظ كلمة "lamp"          (العربية)
> repasar / wiederholen / 復習 / راجع
```

The script can also be run directly:

```bash
python3 scripts/review.py add --word carpet --meaning "alfombra" --ipa "/ˈkɑːpɪt/" --mnemonic "..."
python3 scripts/review.py due
python3 scripts/review.py grade --id carpet --result "lo sé"   # any localized review reply works
python3 scripts/review.py update --id carpet --mnemonic "..."
python3 scripts/review.py stats
```

The library is written to `mnemonic-library.json` in the current directory by default (override it with the global option before the command: `python3 scripts/review.py --library ./my-cards.json due`). It is kept out of git.

---

## How it works

| Layer | What it does | Source |
|---|---|---|
| **Generation** | Keyword Mnemonic: spelling anchor → sound/association + concrete image → meaning. 1–3 anchors from the learner's own language. Private 0–2 self-score on spelling coverage, image strength, meaning landing, interference resistance; redo below 6 or any 0. | Atkinson (1975); `references/method.md` |
| **Scheduling** | SM-2: known / fuzzy / unknown → q = 4 / 3 / 1; 1 day → 6 days → interval × EF; EF floor 1.3. | SuperMemo 2; `references/algorithm.md` |
| **Anti-stuck** | Three consecutive "unknown" replies → leech flag → `update` replaces the mnemonic instead of endlessly shrinking intervals. | `references/algorithm.md` |
| **Localization** | 30 language files: anchor rules, field labels, review replies, triggers, worked example. Anchors never use Chinese homophones for non-Chinese speakers. | `references/langs/` |
| **Library** | Local JSON file, human-readable, no account, no cloud. | `scripts/review.py` |

Why combine the two layers: keyword mnemonics help immediate recall, but delayed retention can fade; the sturdier recipe is **mnemonic + active recall + spaced repetition**. Details in [`references/method.md`](references/method.md) and [`references/algorithm.md`](references/algorithm.md).

---

## Repository layout

```
mnemonic-master-world/
├── SKILL.md                  # triggers, study/review flow, generation rules, boundaries
├── README.md                 # this page
├── assets/
│   └── banner.svg            # hero banner
├── scripts/
│   └── review.py             # SM-2 scheduler + JSON library (Python 3 stdlib)
├── references/
│   ├── languages.md          # 30-language router table
│   ├── langs/                # 30 language files (es … ko)
│   ├── method.md             # mnemonic method: anchors, scene formula, quality score
│   ├── algorithm.md          # SM-2 formulas, review mapping, leech handling
│   └── sources.md            # papers and open-source projects referenced
├── VERSION
└── LICENSE
```

---

## Honest boundaries

**What it can do**

- Generate a "sound-alike + image + split" mnemonic for an English word in any of the 30 supported learner languages
- Schedule due reviews with SM-2 and record known / fuzzy / unknown
- Flag leeches after three consecutive misses and prompt a mnemonic rewrite

**What it cannot do**

| Area | Explanation |
|---|---|
| Pronunciation teaching | Sound-alikes do not match real pronunciation; IPA/audio is the reference |
| Etymology | Non-etymological splits are allowed, but a mnemonic is never presented as etymology |
| Cloud sync | Library is a local JSON file — no account, no sync |
| FSRS | Only SM-2 is implemented; FSRS needs enough review history to tune |
| 0.1.0-beta | Personal-use integration; flows are tested, but not yet validated at scale |

---

## Credits & license

GitHub: [@varesafatcutecow](https://github.com/varesafatcutecow)

Papers, algorithms and open-source projects that informed this skill are listed in [`references/sources.md`](references/sources.md).

MIT — use it, change it, share it.

<div align="center">

**Your language** supplies the hook.<br>
**Mnemonic Master World** makes it stick.<br><br>

MIT License © [varesafatcutecow](https://github.com/varesafatcutecow)

</div>
