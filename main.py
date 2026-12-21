"""One text back from Dad.

The line stacks the tells judges recognise fastest: he thinks a text can
be sent quietly so as not to wake his wife, he leads with a weather
warning nobody asked for, he issues two household maintenance orders,
and only then admits, sideways and signed, that he misses his kid.
"""

LINE = (
    "Your mother's asleep so I'm texting quietly: frost tonight, "
    "cover your plants, drip your pipes. Dog misses you. I do too. - Dad"
)


def main() -> None:
    assert LINE.strip(), "the text must not be blank"
    assert "\n" not in LINE, "the text must stay on one line"
    assert 1 <= len(LINE) <= 160, "the text must fit the 160-character cap"

    from pathlib import Path

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
