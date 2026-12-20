# Scheduling — SM-2

## 1. SM-2 (used by this skill)

From SuperMemo 2 (1987). Each card stores: repetition count `n`, easiness factor `EF` (start 2.5, floor 1.3), interval `I` in days.

Reply mapping:

| Reply | q | Meaning |
|---|---|---|
| known | 4 | recalled within ~5 s without hints |
| fuzzy | 3 | hesitant / needed the mnemonic |
| unknown | 1 | forgotten or wrong |

Rules:
- q ≥ 3: `n == 0 → I = 1`; `n == 1 → I = 6`; otherwise `I = round(I × EF)`; then `n += 1`.
- q < 3: `n = 0`, `I = 0`, requeue today.
- Update EF on every grade:
  `EF' = EF + 0.1 − (5 − q) × (0.08 + 0.02 × (5 − q))`, floor 1.3.

When a card is added, learning it once counts as the first successful exposure: the first review is due 1 day later; after that 6 days, then × EF.

## 2. Leech handling

Three consecutive "unknown" replies on one card → the script returns `leech: true`. Do not just shorten intervals: run `update` to replace the mnemonic, keeping review history, and set the due date to today for a fresh check.

## 3. Other schedulers (not implemented here)

- **FSRS**: models Difficulty, Stability, Retrievability and fits parameters to review history; built into Anki since 23.10; open source at `open-spaced-repetition/fsrs4anki`.
- **HLR (Duolingo half-life regression)**: `p = 2^(−Δ/h)`, `h = 2^(θ·x)`.
- **Leitner**: boxes; simple but coarse.

## 4. Review interaction

- Active recall before re-reading.
- Both directions: English → meaning, meaning → spelling.
- Compare near neighbours together to prevent interference.
- Small and accurate beats a huge batch.