"""Entry for make.fun: The Cold-Email Subject Line Formula."""

ENTRY = "Formula: {Name}: how {peer} cut {metric} {%} in {time}, no {pain}\nExample: Maya: how Linear cut onboarding tickets 31% in 6 weeks, no new hires"
CAP = 280
MAX_WORDS = 39


def main() -> None:
    text = ENTRY + "\n"
    assert len(text) <= CAP, f"{len(text)} chars exceeds cap {CAP}"
    assert len(ENTRY.split()) <= MAX_WORDS, "word limit exceeded"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(ENTRY)
    print(f"({len(text)} chars including newline, cap {CAP})")


if __name__ == "__main__":
    main()
