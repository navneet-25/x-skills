#!/usr/bin/env python3
"""Check an X post draft the way X counts it.

Rules used: a link counts as 23, an emoji counts as 2, CJK characters
count as 2, everything else counts as 1. Limit is 280, or 25000 with
--premium. Also flags hashtags, bait phrases and AI words.
No dependencies. Usage: python3 xcheck.py draft.txt [--premium]
"""
import re
import sys

AI_WORDS = ["delve", "leverage", "robust", "crucial", "pivotal",
            "landscape", "showcase", "game-changer", "unlock",
            "elevate", "seamless", "groundbreaking"]
BAIT = ["agree?", "thoughts?", "rt if", "follow for more",
        "retweet if", "like if you"]
URL_RE = re.compile(r"https?://\S+")

def weighted_len(text):
    total = 0
    text = URL_RE.sub(lambda m: "x" * 23, text)
    for ch in text:
        o = ord(ch)
        if o >= 0x1F300 or o in (0x2764, 0x2B50):
            total += 2
        elif 0x4E00 <= o <= 0x9FFF or 0x3040 <= o <= 0x30FF or 0xAC00 <= o <= 0xD7AF:
            total += 2
        elif o in (0x200D, 0xFE0F):
            total += 0
        else:
            total += 1
    return total

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    premium = "--premium" in sys.argv
    if not args:
        print("usage: python3 xcheck.py draft.txt [--premium]")
        return 2
    text = open(args[0], encoding="utf-8").read().strip()
    limit = 25000 if premium else 280
    n = weighted_len(text)
    problems = []
    if n > limit:
        problems.append(f"length {n}/{limit}, {n-limit} over")
    tags = re.findall(r"#\w+", text)
    if len(tags) > 1:
        problems.append(f"{len(tags)} hashtags, keep 0 or 1")
    low = text.lower()
    for w in AI_WORDS:
        if w in low:
            problems.append(f"AI word: {w}")
    for b in BAIT:
        if b in low:
            problems.append(f"bait phrase: {b}")
    if text.count("\u2014") > 1:
        problems.append("more than one em dash")
    if URL_RE.search(text):
        problems.append("link in post body, move it to a reply unless needed")
    print(f"length {n}/{limit}")
    if problems:
        for p in problems:
            print("FAIL", p)
        return 1
    print("PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
