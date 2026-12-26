"""One Line You Say to Your Alarm Clock — make.fun entry."""

LINE = "Five more minutes — my dreams are still buffering."


def main() -> None:
    print(LINE)
    progress = 12
    for note in ("Still buffering...", "The plot was just getting good...", "One more scene, I promise..."):
        progress = min(99, progress + max(2, round((99 - progress) / 3)))
        print(f"{note} {progress}%")
    print("Buffering at 99% forever. Snooze anyway.")


if __name__ == "__main__":
    main()
