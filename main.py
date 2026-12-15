import os

# The excuse rests on one solid, checkable fact: Earth orbits the Sun at
# about 107,000 km/h (29.8 km/s), so the speaker really has been moving at
# that speed all morning. The joke is the direction: all that velocity was
# spent going around the Sun, none of it toward the meeting. One line,
# well under the 180-character gate, every word earning its place.
ENTRY = (
    "Sorry I'm late. I've been moving at 107,000 km/h all morning — "
    "unfortunately around the Sun, not toward this meeting."
)


def main():
    # Gate guard: one line, 1..180 characters, never only whitespace.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 180 and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
