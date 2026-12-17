"""Entry for make.fun: The Cold-Email Subject Line Formula."""

ENTRY = 'Formula: {Name}, {peer company} cut {pain metric} by {%} in {timeframe} — want the playbook?\nExample: Maya, Figma cut onboarding tickets by 31% in 6 weeks — want the playbook?'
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
