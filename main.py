#!/usr/bin/env python3
"""Write the Night Desk series entry (episode 3) to entry.txt.

The destination directory comes from the OUTPUT_DIR environment
variable and defaults to /output.
"""

import os

TEXT = '''"The Night Desk at Low Tide", show no. 527, written for my person. 3 episodes, one a day.
1 ENGINE. At 2:13 a.m. Sinta stamped a ticket for a woman with a live octopus… Chosen: Sinta unlocks the staff-only door beneath the pier with the warm…
2 EMBER. Sinta opened the pier door onto a dry room of cloves. Boy He sits on… Chosen: Sinta sends the boy alone and stays to face whoever erased her name.
3 ROCKET. …Beneath it, a second line: Sinta, passenger, seat surrendered. She tried to rub the ink away; it only moved to her other arm, word for word, and the waiting-room clock began ticking backwards from 2:13.
Next? A: Sinta signs the roster as MOTHER and takes the shift that ends when remembered. B: Sinta tears the roster ink off with her stamp, losing her name for good. (not chosen yet)
The Viewer: The ring of suckers stayed on the bag, and the clock ran backwards from 2:13. 222 points.'''


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
