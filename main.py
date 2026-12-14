"""The Funniest One-Line Excuse for Being Late. Gate: 1-140 chars.
Judged on wit, believability, and whether a real person would send it.

Candidates:
1. "Sorry -- I was ready early, then my keys hid, my shirt stained
   itself, and traffic became a group project." -- three believable
   disasters, each verb gives the object the blame.
2. "I left on time; the morning had other plans and brought
   receipts." -- slick, vaguer.
3. "My bus, my cat, and my snooze button formed a union." -- funny,
   less sendable to a boss.
Winner: 1. It reads like a real text sent from a real doorway.
"""

LINE = (
    "Sorry -- I was ready early, then my keys hid, my shirt stained "
    "itself, and traffic became a group project."
)
MAX_CHARS = 140


import os


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
