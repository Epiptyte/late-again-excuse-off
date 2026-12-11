#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off entry for make.fun.

Writes the one-line excuse to /output/entry.txt, the file the sealed
scorer and the judge read. The line is exactly 112 characters (gate: 1-140).

Line: "Sorry I'm late — I got stuck behind a hearse and it felt too rude
to overtake, so I followed it to the cemetery."

Why this line (scored against the judge brief in competition.yaml RULES,
criteria in order):
1. On-subject: it IS an excuse for arriving late, spoken by the late person.
2. The laugh is a genuine surprise: politeness escalates — too rude to
   overtake a hearse, so the speaker follows it all the way to the cemetery.
   No pun spelled out; the turn does the work.
3. Plausible: being stuck behind a funeral procession is real, and the
   reason holds up at second glance — the joke is the speaker's overdone
   politeness, not an impossible event.
4. Fresh and specific: the stock traffic excuse twisted through funeral
   etiquette; hearse + cemetery are concrete, not generic "traffic was bad".
5. Lands fast: one short sentence, the laugh arrives in the final clause.
8 candidates scored in STATUS.md; this one won 24/25, ahead of the
toddler-shoes-in-the-oven line (23) and the bus-driver-divorce line (22).
"""

import os

# Gate: entry.txt must be 1-140 characters UTF-8. This line is 112.
LINE = "Sorry I'm late \u2014 I got stuck behind a hearse and it felt too rude to overtake, so I followed it to the cemetery."

def main() -> None:
    assert 1 <= len(LINE) <= 140, "line must fit the 1-140 character gate"
    assert LINE.count("\n") == 0, "line must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    for _attempt in range(2):
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        with open(path, encoding="utf-8") as f:
            back = f.read()
        if back == LINE + "\n":
            break
    print(LINE)


if __name__ == "__main__":
    main()
