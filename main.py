"""Write one text from an alarm clock after the fifth snooze."""

from pathlib import Path

LINE = (
    "That's five. I've texted your 9 a.m. 'running late,' your "
    "blanket 'he chose you,' and last-night you 'we need to talk.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 139
    assert "\n" not in LINE and LINE.strip() == LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
