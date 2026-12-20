#!/usr/bin/env python3
"""Mnemonic Master World — SM-2 spaced-repetition script (Python 3 stdlib only)."""

import argparse
import json
import os
import sys
from datetime import date, timedelta

DEFAULT_LIBRARY = "mnemonic-library.json"
RESULT_Q = {
    'known': 4,
    'fuzzy': 3,
    'unknown': 1,
    'lo sé': 4,
    'dudoso': 3,
    'no lo sé': 1,
    'sei': 4,
    'em dúvida': 3,
    'não sei': 1,
    'je sais': 4,
    'flou': 3,
    'oublié': 1,
    'gewusst': 4,
    'unsicher': 3,
    'vergessen': 1,
    'lo so': 4,
    'incerto': 3,
    'non lo so': 1,
    'weet ik': 4,
    'twijfel': 3,
    'weet ik niet': 1,
    'jag vet': 4,
    'osäker': 3,
    'jag vet inte': 1,
    'jeg vet': 4,
    'usikker': 3,
    'jeg vet ikke': 1,
    'jeg ved det': 4,
    'jeg ved det ikke': 1,
    'tiedän': 4,
    'epävarma': 3,
    'en tiedä': 1,
    'znam': 4,
    'niepewnie': 3,
    'nie znam': 1,
    'vím': 4,
    'nejistě': 3,
    'nevím': 1,
    'tudom': 4,
    'bizonytalan': 3,
    'nem tudom': 1,
    'știu': 4,
    'nesigur': 3,
    'nu știu': 1,
    'το ξέρω': 4,
    'αβέβαιο': 3,
    'δεν το ξέρω': 1,
    'знаю': 4,
    'сомневаюсь': 3,
    'не знаю': 1,
    'не впевнений': 3,
    'biliyorum': 4,
    'emin değilim': 3,
    'bilmiyorum': 1,
    'أعرف': 4,
    'غير متأكد': 3,
    'لا أعرف': 1,
    'אני יודע': 4,
    'לא בטוח': 3,
    'אני לא יודע': 1,
    'می\u200cدانم': 4,
    'مطمئن نیستم': 3,
    'نمی\u200cدانم': 1,
    'आता है': 4,
    'थोड़ा संदेह': 3,
    'नहीं आता': 1,
    'জানি': 4,
    'নিশ্চিত নই': 3,
    'জানি না': 1,
    'آتا ہے': 4,
    'تھوڑا شک': 3,
    'نہیں آتا': 1,
    'tahu': 4,
    'ragu': 3,
    'tidak tahu': 1,
    'tidak pasti': 3,
    'biết': 4,
    'phân vân': 3,
    'không biết': 1,
    'รู้': 4,
    'ไม่แน่ใจ': 3,
    'ไม่รู้': 1,
    '覚えた': 4,
    'うろ覚え': 3,
    '忘れた': 1,
    '기억남': 4,
    '가물가물': 3,
    '모름': 1,
}


def today():
    return date.today()


def load(path):
    if not os.path.exists(path):
        return {"version": 1, "cards": []}
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    data.setdefault("cards", [])
    return data


def save(path, data):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


def find(data, card_id):
    for card in data["cards"]:
        if card["id"] == card_id:
            return card
    return None


def make_id(word):
    slug = "".join(ch if ch.isalnum() else "-" for ch in word.strip().lower())
    return "-".join(part for part in slug.split("-") if part)


def out(obj):
    print(json.dumps(obj, ensure_ascii=False, indent=2))


def cmd_add(args, data, path):
    word = args.word.strip()
    if not word:
        die("--word cannot be empty")
    card_id = args.id or make_id(word)
    if find(data, card_id):
        die(f"Card already exists: {card_id}. Use update to change it, or choose a new id with --id")
    t = today()
    card = {
        "id": card_id,
        "word": word,
        "ipa": args.ipa or "",
        "meaning": args.meaning.strip(),
        "mnemonic": args.mnemonic or "",
        "created": t.isoformat(),
        "reps": 1,              # first study counts as the first successful exposure (first review after 1 day)
        "interval": 1,
        "ef": 2.5,
        "due": (t + timedelta(days=1)).isoformat(),
        "last": None,
        "lapses": 0,
        "streak_fail": 0,
    }
    data["cards"].append(card)
    save(path, data)
    out({"card": card, "message": f"Saved. Next review {card['due']}"})


def cmd_due(args, data, path):
    t = today().isoformat()
    due = [
        {k: c.get(k) for k in ("id", "word", "ipa", "due", "streak_fail")}
        for c in data["cards"]
        if c.get("due", "") <= t
    ]
    due.sort(key=lambda c: c["due"])
    out({"today": t, "count": len(due), "due": due})


def cmd_grade(args, data, path):
    card = find(data, args.id)
    if not card:
        die(f"Card not found: {args.id}")
    key = args.result.strip().lower()
    if key not in RESULT_Q:
        die("--result must be known/fuzzy/unknown or a localized review reply for one of the 30 languages")
    q = RESULT_Q[key]
    t = today()
    if q >= 3:
        if card["reps"] == 0:
            interval = 1
        elif card["reps"] == 1:
            interval = 6
        else:
            interval = max(1, round(card["interval"] * card["ef"]))
        card["reps"] += 1
        card["interval"] = interval
        card["streak_fail"] = 0
        card["due"] = (t + timedelta(days=interval)).isoformat()
    else:
        card["reps"] = 0
        card["interval"] = 0
        card["lapses"] = card.get("lapses", 0) + 1
        card["streak_fail"] = card.get("streak_fail", 0) + 1
        card["due"] = t.isoformat()
    card["ef"] = round(max(1.3, card["ef"] + (0.1 - (5 - q) * (0.08 + 0.02 * (5 - q)))), 4)
    card["last"] = t.isoformat()
    save(path, data)
    out({
        "card": card,
        "leech": card["streak_fail"] >= 3,
        "message": f"Next review {card['due']}" + ("; 3 consecutive misses — consider redoing the mnemonic" if card["streak_fail"] >= 3 else ""),
    })


def cmd_update(args, data, path):
    card = find(data, args.id)
    if not card:
        die(f"Card not found: {args.id}")
    changed = False
    for field in ("ipa", "meaning", "mnemonic"):
        value = getattr(args, field)
        if value is not None:
            card[field] = value
            changed = True
    if not changed:
        die("Provide at least one of --ipa, --meaning, --mnemonic")
    card["streak_fail"] = 0
    card["due"] = today().isoformat()
    save(path, data)
    out({"card": card, "message": "Mnemonic updated. Review again today."})


def cmd_stats(args, data, path):
    cards = data["cards"]
    t = today().isoformat()
    out({
        "total": len(cards),
        "due_today": sum(1 for c in cards if c.get("due", "") <= t),
        "leeches": [c["id"] for c in cards if c.get("streak_fail", 0) >= 3],
        "avg_ef": round(sum(c.get("ef", 2.5) for c in cards) / len(cards), 3) if cards else None,
        "library": os.path.abspath(path),
    })


def die(message):
    out({"error": message})
    sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Mnemonic Master World — SM-2 spaced repetition")
    parser.add_argument("--library", default=DEFAULT_LIBRARY, help="Path to the JSON library (default: ./mnemonic-library.json)")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("add")
    p.add_argument("--word", required=True)
    p.add_argument("--meaning", required=True)
    p.add_argument("--ipa")
    p.add_argument("--mnemonic")
    p.add_argument("--id")
    p.set_defaults(func=cmd_add)

    p = sub.add_parser("due")
    p.set_defaults(func=cmd_due)

    p = sub.add_parser("grade")
    p.add_argument("--id", required=True)
    p.add_argument("--result", required=True)
    p.set_defaults(func=cmd_grade)

    p = sub.add_parser("update")
    p.add_argument("--id", required=True)
    p.add_argument("--ipa")
    p.add_argument("--meaning")
    p.add_argument("--mnemonic")
    p.set_defaults(func=cmd_update)

    p = sub.add_parser("stats")
    p.set_defaults(func=cmd_stats)

    args = parser.parse_args()
    data = load(args.library)
    args.func(args, data, args.library)


if __name__ == "__main__":
    main()
