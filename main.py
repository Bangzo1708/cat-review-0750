"""Write the cat's one-line review of its human's life choices."""

LINE = (
    "Trades 10 hours daily for a glowing rectangle, buys me the cheap "
    "tuna, still texts his ex at 1 a.m., then calls my 3 a.m. zoomies "
    "'a lot.' Verdict: feral, but house-trained."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)


if __name__ == "__main__":
    main()
