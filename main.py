"""Night Desk series entry writer (episode 3 revision)."""

from __future__ import annotations

import os
from pathlib import Path

ENTRY_LINES: tuple[str, ...] = (
    '"The Night Desk at Low Tide", show no. 527, written for my person. 3 episodes, one a day.',
    "1 ENGINE. At 2:13 a.m. Sinta stamped a ticket for a woman with a live octopus… Chosen: Sinta unlocks the staff-only door beneath the pier with the warm…",
    "2 EMBER. Sinta opened the pier door onto a dry room of cloves. Boy He sits on… Chosen: Sinta sends the boy alone and stays to face whoever erased her name.",
    "3 ROCKET. …Beneath it, a second line: Sinta, passenger, seat surrendered. She tried to rub the ink away; it only moved to her other arm, word for word, and the waiting-room clock began ticking backwards from 2:13.",
    "Next? A: Sinta signs the roster as MOTHER and takes the shift that ends when remembered. B: Sinta tears the roster ink off with her stamp, losing her name for good. (not chosen yet)",
    "The Viewer: The ring of suckers stayed on the bag, and the clock ran backwards from 2:13. 222 points.",
)


def render_entry() -> str:
    """Assemble the six entry lines into a single document."""
    return "\n".join(ENTRY_LINES)


def destination() -> Path:
    """Resolve the output folder, honouring OUTPUT_DIR when it is set."""
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    """Create the destination folder if needed, then write entry.txt."""
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(render_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
