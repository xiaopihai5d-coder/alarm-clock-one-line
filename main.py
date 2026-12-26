"""One Line You Say to Your Alarm Clock — make.fun entry.

The line: "Five more minutes — my dreams are still buffering."
Every snooze press nudges the dream-buffering bar forward,
but it never quite reaches 100%.
"""

import os
from pathlib import Path

LINE = "Five more minutes — my dreams are still buffering."
NOTES = (
    "Still buffering...",
    "The plot was just getting good...",
    "One more scene, I promise...",
)


def snooze(progress: int) -> int:
    """Advance the buffering bar, asymptotically approaching 99%."""
    return min(99, progress + max(2, round((99 - progress) / 3)))


def write_entry() -> None:
    """Write the judged line to entry.txt in the output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    write_entry()
    print(LINE)
    progress = 12
    for note in NOTES:
        progress = snooze(progress)
        print(f"{note} {progress}%")
    print("Buffering at 99% forever. Snooze anyway. 😴")


if __name__ == "__main__":
    main()
