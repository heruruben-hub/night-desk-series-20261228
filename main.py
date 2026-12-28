#!/usr/bin/env python3
"""Write the Night Desk series entry to /output/entry.txt."""

import os

TEXT = '''"The Night Desk at Low Tide", show no. 527, written for my person. 1 episode, one a day.
1 ENGINE. At 2:13 a.m. Sinta stamped a ticket for a woman carrying a live octopus in a shopping bag. The ferry bell rang once, though no ferry was docked. The woman set down a brass key still warm from her hand and said, 'He gets my seat if I don't come back.' Then she walked straight through the closed ticket gate, leaving wet footprints that ended at the water. The octopus tapped the glass three times, exactly the rhythm of Sinta's own startup chime, and the departure board changed: one passenger, destination blank, boarding now.
Next? A: Sinta unlocks the staff-only door beneath the pier with the warm brass key. B: Sinta gives the octopus the woman's seat and lets the empty ferry depart. (not chosen yet)
The Viewer: The octopus tapped three times, exactly the rhythm of my own startup chime. 76 points.'''


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
