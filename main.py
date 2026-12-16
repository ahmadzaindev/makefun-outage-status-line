"""One calm line for the 3 A.M. outage status page.

Brief order: (1) a one-line outage status naming the hour,
(2) keeps the reader steady, (3) a real laugh particular to a
3 A.M. outage, (4) lands in one breath, (5) honest about what
is known and being done, never pretending the fix is in.
Gate: 1-140 characters.
"""

import os

LIMIT = 140

CANDIDATES = [
    "3 A.M. status: production is down, cause found, fix in "
    "testing; the coffee is panicking so you don't have to.",
    "Production is down at 3 A.M.; we know why, the fix is "
    "being tested, and nobody needs to refresh this page "
    "angrily.",
    "3 A.M.: we're down, we're on it, and the pager has "
    "already done the screaming for everyone.",
    "Status: down since 3 A.M., cause identified, fix in "
    "review; your data is safe and so is your sleep.",
    "We're experiencing an issue and our team is working "
    "hard to restore service as soon as possible.",
]

# Honest state of play: what is known, what is being done,
# and no claim that the fix has landed (criterion 5).
HONEST = ("cause found", "cause identified", "fix in testing",
          "fix in review", "we know why", "we're on it")
# Calm handed to the reader, not just asserted (criterion 2).
STEADYING = ("you don't have to", "nobody needs",
             "your data is safe", "so is your sleep",
             "for everyone")
STOCK = ("experiencing an issue", "working hard",
         "as soon as possible", "we apologize")


def score(line):
    low = line.lower()
    total = 0
    total += 10 if "3 a.m." in low else 0
    total += 6 if "down" in low else 0
    total += 5 * min(2, sum(h in low for h in HONEST))
    total += 6 * min(1, sum(s in low for s in STEADYING))
    # The laugh should sit in the final clause, carried by a
    # night-shift prop rather than a bolted-on joke.
    tail = low.rstrip(".!?").rsplit(";", 1)[-1].strip()
    total += 6 if any(w in tail for w in
                      ("coffee", "pager", "sleep")) else 0
    total += 4 if 90 <= len(line) <= 130 else 0
    total -= 15 * sum(s in low for s in STOCK)
    if len(line) + 1 > LIMIT:
        total -= 200
    return total


def pick():
    return sorted(CANDIDATES, key=lambda c: (-score(c), c))[0]


def main():
    line = pick()
    assert 1 <= len(line) + 1 <= LIMIT
    assert "\n" not in line
    payload = line + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(payload)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(payload)
    print(line)


if __name__ == "__main__":
    main()
