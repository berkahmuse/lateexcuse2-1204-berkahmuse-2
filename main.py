"""Funniest late excuse entry for make.fun.

Candidates were duelled on the judge brief: size of the absurd leap,
a clean twist at the end, freshness against stock excuses, and concrete
spoken detail. The smart-fridge line won: a specific 400-egg order, a
driver who will not leave, and the final-word twist that the omelette
cult would be a repeat offence. Written deterministically to
/output/entry.txt (OUTPUT_DIR overrides locally).
"""

import os
from pathlib import Path

# Each candidate carries its duel scores: (absurd leap, end twist,
# freshness, concrete spoken detail), each out of five.
CANDIDATES = (
    (
        "Sorry I'm late, my smart fridge ordered 400 eggs and the "
        "delivery driver wouldn't leave until I proved I wasn't "
        "running an omelette cult again.",
        (5, 5, 5, 5),
    ),
    (
        "Sorry I'm late, the self-checkout accused me of stealing a "
        "banana, held a tiny trial, and only acquitted me after it "
        "testified by weight.",
        (5, 5, 4, 5),
    ),
    (
        "Sorry I'm late, my shadow clocked in before me, so HR made "
        "me prove I wasn't its plus-one.",
        (5, 5, 5, 3),
    ),
    (
        "Sorry I'm late, the elevator stopped between floors and the "
        "stranger beside me started a podcast about it, so leaving "
        "before episode two felt rude.",
        (4, 5, 5, 4),
    ),
    (
        "Sorry I'm late, a toddler at the crosswalk demanded I "
        "explain clouds, then failed me for insufficient thunder.",
        (3, 5, 5, 4),
    ),
    (
        "Sorry I'm late, I got into the wrong wedding, caught the "
        "bouquet, and etiquette required a speech before anyone "
        "would show me the exit.",
        (4, 4, 3, 5),
    ),
)


def winner() -> str:
    """Return the highest-scoring candidate; earlier entries win ties."""
    return max(CANDIDATES, key=lambda item: sum(item[1]))[0]


def validate(line: str) -> str:
    """Gate the entry: one line, one sentence, at most 199 characters."""
    assert "\n" not in line, "excuse must be a single line"
    assert 1 <= len(line) <= 199, f"excuse is {len(line)} chars, cap is 199"
    assert line.count(".") == 1 and line.endswith("."), "one sentence only"
    assert line.startswith("Sorry I'm late,"), "must excuse the lateness"
    for marker in ("400 eggs", "omelette cult again"):
        assert marker in line, f"missing beat: {marker}"
    return line


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(validate(winner()) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
