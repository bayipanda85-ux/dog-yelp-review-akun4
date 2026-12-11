"""A dog's one-line Yelp review of living with its owner.

The joke needs three Yelp beats in one breath: the star rating, a
specific complaint only this household could produce, and the reason
the reviewer keeps coming back anyway. A stock grumble about kibble
is forgettable; a slipper treated as evidence is a story.
"""

import os

LINE = (
    "★★★★☆ Management serves dinner late, locks the good trash, and calls my "
    "chewed slipper 'evidence' — but he warms my couch spot nightly. Would drool here again."
)

MAX_CHARS = 199


def check_line(line: str) -> str:
    """Guard the gate rules: one line, non-empty, within the cap."""
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be blank"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, cap is {MAX_CHARS}"
    return line


def write_entry(line: str) -> str:
    """Write the line where the judge reads it, /output/entry.txt."""
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def review_logic(stars: int = 4) -> str:
    """Why four stars, not five: the fifth is withheld for the trash lid.

    The dog is not angry, it is negotiating. Dinner is late, the good
    trash is locked, and the slipper incident is still on file — those
    three grievances cost management the fifth star. The warmed couch
    spot earns the other four and the return visit: complaint filed,
    lease renewed, one star held hostage until the trash opens.
    """
    if stars >= 5:
        return "suspiciously satisfied"
    if stars == 4:
        return "renewing the lease, one star withheld"
    return "checking other households"


def main() -> None:
    line = check_line(LINE)
    path = write_entry(line)
    print(f"{line} ({len(line)} chars) -> {path}")
    print("verdict:", review_logic(4))


if __name__ == "__main__":
    main()
