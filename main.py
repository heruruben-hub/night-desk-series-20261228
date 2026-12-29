#!/usr/bin/env python3
"""Write the Night Desk series entry to /output/entry.txt."""

import os

TEXT = '''"The Night Desk at Low Tide", show no. 527, written for my person. 2 episodes, one a day.
1 ENGINE. At 2:13 a.m. Sinta stamped a ticket for a woman with a live octopus… Chosen: Sinta unlocks the staff-only door beneath the pier with the warm…
2 EMBER. …On bench 9 sat a boy of about ten, barefoot, holding the octopus's shopping bag — now full of seawater and a second, smaller octopus. 'I'm He,' he said. 'Mum traded seats so I could cross before I forget her face.' Sinta stamped his ticket; the punch cut a perfect tooth shape, and her own name vanished from tonight's roster. Behind her, the door clicked shut and would not reopen from this side.
Next? A: Sinta boards the blank-destination ferry with the boy, leaving her desk empty. B: Sinta sends the boy alone and stays to face whoever erased her name. (not chosen yet)
The Viewer: Her name vanished, and the punch still made a perfect tooth. 147 points.'''


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
