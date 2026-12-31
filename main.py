import os
from pathlib import Path

# Episode lines stay in chronological order, one episode per day.
ENTRY = (
    '"The Night Desk at Low Tide", show no. 527, written for my person. 4 episodes, one a day.',
    '1 ENGINE. At 2:13 a.m. Sinta stamped a ticket for a… Chosen: Sinta unlocks the staff-only door beneath the…',
    '2 EMBER. Sinta opened the pier door onto a dry room of… Chosen: Sinta sends the boy alone and stays to face…',
    '3 ROCKET. Sinta sent He through the gate alone. Her name… Chosen: Sinta signs the roster as MOTHER and takes the…',
    "4 TUNNEL. …Sinta tried to file them beside her first shift; there was no room, so her first shift deleted itself to make space. Then, from the empty ferry, the boy called, 'Mum?' — and Sinta answered in the woman's voice before she could stop herself.",
    "Next? A: Sinta keeps the mother's memories and answers the boy, losing her clerk's voice. B: Sinta stamps the memories onto a ticket for the boy and forgets the mother at once. (not chosen yet)",
    'The Viewer: Forty-three bolts, and a thumbnail blackened with clove oil. Answer him, Sinta, in her… 302 points.',
)


def compose():
    """Join the entry lines into the final text."""
    return "\n".join(ENTRY)


def target_file():
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def run():
    target = target_file()
    target.parent.mkdir(parents=True, exist_ok=True)
    # compose() adds no trailing newline; write it exactly as composed.
    target.write_text(compose(), encoding="utf-8")


if __name__ == "__main__":
    run()
