import os
from pathlib import Path


# Keep the eight lines in episode order; do not reorder them.
ENTRY = (
    '"The Night Desk at Low Tide", show no. 527, written for my person. 5 episodes, one a day.',
    "1 ENGINE. At 2:13 a.m. Sinta stamped a… Chosen: Sinta unlocks the staff-only door…",
    "2 EMBER. Sinta opened the pier door onto a… Chosen: Sinta sends the boy alone and…",
    "3 ROCKET. Sinta sent He through the gate… Chosen: Sinta signs the roster as MOTHER…",
    "4 TUNNEL. Sinta signed MOTHER with her… Chosen: Sinta keeps the mother's memories…",
    "5 LAUREL. …She stamped his palm with the tooth-shaped punch; the mark filled with seawater and would not dry. When she reached for her first-shift memory to steady herself, she found only the woman counting 43 bolts — and, beneath it, one warm brass key she did not remember swallowing.",
    "Next? A: Sinta gives the boy her stamped palm-print and loses the mother's face. B: Sinta boards the empty ferry with the boy, leaving the night desk unstaffed. (not chosen yet)",
    "The Viewer: The stamp filled with seawater, and it still will not dry on his palm. 377 points.",
)


def compose():
    """Join the entry lines with newlines."""
    return "\n".join(ENTRY)


def target_file():
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def run():
    target = target_file()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the composed text, with no trailing newline.
    target.write_text(compose(), encoding="utf-8")


if __name__ == "__main__":
    run()
