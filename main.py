"""Tulis teks entry episode 4 ke berkas keluaran."""

import os
from pathlib import Path


LINES = [
    '"The Night Desk at Low Tide", show no. 527, written for my person. 4 episodes, one a day.',
    "1 ENGINE. At 2:13 a.m. Sinta stamped a ticket for a… Chosen: Sinta unlocks the staff-only door beneath the…",
    "2 EMBER. Sinta opened the pier door onto a dry room of… Chosen: Sinta sends the boy alone and stays to face…",
    "3 ROCKET. Sinta sent He through the gate alone. Her name… Chosen: Sinta signs the roster as MOTHER and takes the…",
    "4 TUNNEL. …Sinta tried to file them beside her first shift; there was no room, so her first shift deleted itself to make space. Then, from the empty ferry, the boy called, 'Mum?' — and Sinta answered in the woman's voice before she could stop herself.",
    "Next? A: Sinta keeps the mother's memories and answers the boy, losing her clerk's voice. B: Sinta stamps the memories onto a ticket for the boy and forgets the mother at once. (not chosen yet)",
    "The Viewer: Forty-three bolts, and a thumbnail blackened with clove oil. Answer him, Sinta, in her… 302 points.",
]


# Teks digabung apa adanya; lokasi keluaran mengikuti OUTPUT_DIR.
def build_text():
    return "\n".join(LINES)


def output_path():
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main():
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(build_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
