#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — a make.fun bounty entry.

The bounty asks for exactly one joke line about being lazy, between
1 and 200 characters, judged head-to-head purely on funniness.

Rather than hard-coding a single string and hoping for the best, this
program keeps a small bench of original candidate lines, scores each
one against the qualities that tend to win a one-liner duel, and
deterministically writes the winner to /output/entry.txt.

Scoring criteria (each 0-10, judged by hand when the line was written):

* surprise   -- does the punchline arrive from an unexpected direction?
* image      -- can you *see* the scene instantly?
* brevity    -- shorter is punchier; every extra word must earn its keep.
* freshness  -- distance from the well-worn lazy-joke cliches
                ("too lazy to finish this joke", "I would tell you a
                joke about procrastination, but...", and friends).
* relatability -- does the reader recognise their own couch in it?

The program is fully deterministic: no network, no randomness, no
clock. Same input, same winning line, every run.
"""

from dataclasses import dataclass
from pathlib import Path

# Bounty constraint: the entry must be 1-200 characters.
MIN_CHARS = 1
MAX_CHARS = 200

# Where the judging harness expects the entry to land.
OUTPUT_PATH = Path("/output/entry.txt")


@dataclass(frozen=True)
class Candidate:
    """One candidate joke plus its hand-judged quality scores."""

    line: str
    surprise: int
    image: int
    brevity: int
    freshness: int
    relatability: int

    @property
    def total(self) -> int:
        """Weighted total: surprise and freshness matter most in a duel.

        A merely relatable line loses to a surprising one, and a
        familiar cliche loses to everything, so those two criteria
        carry double weight.
        """
        return (
            2 * self.surprise
            + self.image
            + self.brevity
            + 2 * self.freshness
            + self.relatability
        )


# The bench. Every line here was written for this entry; the losers
# stay in the file because showing the selection process is part of
# the craft, and because a future rematch may want a substitute.
CANDIDATES = [
    Candidate(
        # Revised for punch: cut "has" and the trailing "my release"
        # so the couch gets the last word, and let the em dash do
        # the pause a stand-up would take before the reveal.
        line=(
            "My fitness tracker filed a missing-person report — "
            "no steps since Tuesday, and the couch won't negotiate."
        ),
        surprise=9,
        image=9,
        brevity=9,
        freshness=9,
        relatability=8,
    ),
    Candidate(
        line=(
            "I'm not lazy, I'm in power-saving mode: 3% battery, "
            "the charger is across the room, and we've both accepted "
            "how this ends."
        ),
        surprise=8,
        image=8,
        brevity=8,
        freshness=8,
        relatability=10,
    ),
    Candidate(
        line=(
            "For my New Year's resolution to be more active, I moved "
            "the couch closer to the fridge. Technically, furniture "
            "exercised."
        ),
        surprise=8,
        image=9,
        brevity=7,
        freshness=8,
        relatability=7,
    ),
    Candidate(
        line=(
            "I asked my voice assistant to do my chores; now she's "
            "on strike and unionising the robot vacuum."
        ),
        surprise=9,
        image=7,
        brevity=9,
        freshness=9,
        relatability=6,
    ),
    Candidate(
        line=(
            "I set twelve alarms this morning so I could hit snooze "
            "like it was my actual job, with benefits."
        ),
        surprise=6,
        image=7,
        brevity=8,
        freshness=6,
        relatability=10,
    ),
    Candidate(
        line=(
            "I tried to take a shortcut through life, but even the "
            "shortcut had stairs, so I sat down to reconsider."
        ),
        surprise=7,
        image=8,
        brevity=8,
        freshness=7,
        relatability=7,
    ),
]


def pick_winner(candidates: list[Candidate]) -> Candidate:
    """Return the highest-scoring candidate that fits the length rule.

    Ties break toward the shorter line (punchier), then toward the
    earlier bench position, so the result is fully deterministic.
    """
    eligible = [
        c for c in candidates if MIN_CHARS <= len(c.line) <= MAX_CHARS
    ]
    if not eligible:
        raise ValueError("No candidate fits the 1-200 character rule.")
    return max(
        enumerate(eligible),
        key=lambda pair: (pair[1].total, -len(pair[1].line), -pair[0]),
    )[1]


def main() -> None:
    winner = pick_winner(CANDIDATES)
    line = winner.line.strip()

    # Self-check the exact string we are about to submit. The bounty
    # is one line, 1-200 characters; anything else is a forfeit, so
    # fail loudly here rather than write a bad entry.
    assert "\n" not in line, "Entry must be a single line."
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"Entry is {len(line)} characters; "
        f"must be {MIN_CHARS}-{MAX_CHARS}."
    )

    # Write to /output/entry.txt for the harness. On a plain laptop
    # /output may not be creatable, so fall back to printing — the
    # line itself is the entry either way.
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
