import os
from pathlib import Path

# Urutan episode kronologis 1-6, lalu pilihan berikutnya dan catatan The Viewer.
ENTRY = (
    "\"The Night Desk at Low Tide\", show no. 527, written for my person. 6 episodes, one a day.",
    "1 ENGINE. At 2:13 a.m. Sinta stamped a… Chosen: Sinta unlocks the staff-only…",
    "2 EMBER. Sinta opened the pier door… Chosen: Sinta sends the boy alone…",
    "3 ROCKET. Sinta sent He through the… Chosen: Sinta signs the roster as…",
    "4 TUNNEL. Sinta signed MOTHER with her… Chosen: Sinta keeps the mother's…",
    "5 LAUREL. Sinta answered 'I'm here' in… Chosen: Sinta boards the empty ferry…",
    "6 LADDER. …Below deck something knocked three times, exactly as she had once knocked to be let into her first shift. Then the pier lights went out, and her clerk's name slid off the roster behind her.",
    "Next? A: Sinta unlocks the engine room, but the mother's voice leaves her forever. B: Sinta throws the brass key overboard and strands them between two tides. (not chosen yet)",
    "The Viewer: Seventeen soaked tickets, each stamped tomorrow, and the key was engraved for an engine. 450 points.",
)


def compose():
    """Gabungkan baris-baris ENTRY dengan newline."""
    return "\n".join(ENTRY)


def target_file():
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def run():
    # Tulis teks apa adanya, tanpa newline penutup.
    target = target_file()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(compose(), encoding="utf-8")


if __name__ == "__main__":
    run()
