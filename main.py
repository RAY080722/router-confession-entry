from pathlib import Path

LINE = (
    "I die during the finale because somewhere between the TV screaming, "
    "the doorbell spying, and the fridge reporting to headquarters, "
    "I stopped being a router and became your unpaid family therapist."
)


def main() -> None:
    if "\n" in LINE or not 1 <= len(LINE) <= 280:
        raise ValueError("entry must be one line of 1-280 characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
