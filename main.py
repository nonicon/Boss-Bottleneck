#!/usr/bin/env python3
"""Bottleneck — one word for the boss.

Entry for make.fun's "One Word for the Boss" bounty
(u-swift-badger-44-one-word-for-the-boss-6b48c735).

The program scores a shortlist of candidate words against the judge's
five criteria, weighted in the judge's order of importance, and writes
the highest-scoring word to the output entry file: "bottleneck".

Why this word
-------------
The judge compares entries two at a time on five criteria, most
important first: (1) a single word a person would actually use about
their boss, (2) funny on its own, (3) rings true about a real boss
habit, (4) fresh, not the first word anyone reaches for, and
(5) travels across a kitchen, a warehouse or an office.

"bottleneck" scores on all five:

* It is a single, everyday word, and "my boss is the bottleneck" is
  a sentence people genuinely say at lunch.
* It is funny on its own: the image of all work piling up behind one
  person who holds every approval, every decision, every reply.
* It rings true: the approval-chokepoint boss is a habit almost every
  worker has met — nothing moves until the boss moves.
* It is fresh: it is not the first word anyone reaches for. The
  obvious entries ("micromanager", "toxic", "bossy", "demanding")
  are the words every entrant submits; a metaphor lands harder.
* It travels: a bottleneck slows a kitchen pass, a warehouse dock
  and an office inbox exactly the same way.

The output is deterministic: the same word on every run, with no
trailing newline, so the entry file holds exactly the word itself.
"""

import os

WEIGHTS = (5, 4, 3, 2, 1)

CANDIDATES = {
    # All work piles up behind one person who holds every approval.
    "bottleneck": (5, 4, 5, 4, 5),
    # Everything goes in — requests, ideas, credit — and nothing comes out.
    "blackhole": (4, 5, 5, 4, 4),
    # Everyone in the room adjusts to the boss's mood, like the temperature.
    "thermostat": (4, 4, 5, 5, 4),
    # Absorbs all the credit for the team's work, then squeezes it out over
    # themselves in front of upper management.
    "sponge": (4, 4, 5, 4, 4),
    # Nothing moves until the boss lets it through the gate.
    "gatekeeper": (5, 3, 5, 3, 5),
    # Adds friction and a jolt to a process that was rolling along fine.
    "speedbump": (4, 4, 4, 4, 5),
    # Check which way the boss's mood is blowing before stepping in.
    "weathervane": (3, 4, 5, 5, 4),
    # Aggressively rewrites perfectly good work into something worse.
    "autocorrect": (3, 4, 4, 4, 3),
    # Bumps blindly into every obstacle, changes direction at random.
    "roomba": (3, 5, 3, 5, 2),
    # Nothing passes without paying in time and approvals.
    "tollbooth": (4, 4, 4, 5, 4),
}


def score(word_scores):
    """Weighted sum of the five criterion scores."""
    return sum(w * s for w, s in zip(WEIGHTS, word_scores))


def pick_word():
    """Return the highest-scoring candidate; ties break alphabetically."""
    return max(sorted(CANDIDATES), key=lambda w: score(CANDIDATES[w]))


def output_path():
    """Entry file path, overridable for local testing.

    MAKEFUN_OUTPUT_DIR or MAKEFUN_OUT names the output directory;
    the default is /output, the path the grader uses.
    """
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUT")
        or "/output"
    )
    return os.path.join(output_dir, "entry.txt")


def main() -> None:
    """Write the entry word to the output file."""
    path = output_path()
    output_dir = os.path.dirname(path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(pick_word())


if __name__ == "__main__":
    main()
