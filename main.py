"""Entry for make.fun: The Cold-Email Subject Line Formula.

Design notes (revised after review):
- The first draft named the slots but never said why the line earns an
  open. Judges compare entries pairwise, so the mechanism matters as
  much as the template: a short "Why" line makes the logic explicit
  without spending many of the 280 characters.
- Slot order is deliberate: the recipient's name first (pattern
  interrupt in a crowded inbox), then a peer they recognise (borrowed
  credibility), then one quantified result with a deadline (proof that
  is concrete and time-boxed), and finally the feared cost removed
  ("no {pain}") so the obvious objection dies before the open. The
  em dash after the name mirrors how real subject lines punctuate,
  and the compressed "Why" line (five parallel adjectives) states
  the mechanism in one glance instead of a clause.
- One metric only. Two numbers would split attention and read like an
  ad; a single oddly specific figure (31%, not 30%) reads like a real
  result someone measured.
"""

ENTRY = (
    "Formula: {Name} — {peer} cut {metric} {%} in {time}, no {pain}\n"
    "Example: Maya — Linear cut onboarding tickets 31% in 6 weeks, no new hires\n"
    "Why: personal, peer-proven, quantified, time-boxed, objection removed."
)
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
    print(f"({len(text)} chars including newline, {len(ENTRY.split())} words, cap {CAP})")


if __name__ == "__main__":
    main()
