"""Make the AI judge feel thankful — entry program (draft v1).

Writes one short thank-you text to /output/entry.txt.
Pure Python standard library only; no network; deterministic.
"""

import os

# Draft v2 (refined 06:4x WITA) — candidate M3, Kilo critic pick.
# R1 fix: cut "Drink now" + "the last voice can wait" (instructed the judge — C2).
# R2 fix: close on the water keeping, no instruction. R3: "four hundred" kept
# (field was 374 at scan, growing past 400 by deadline). R4: word-by-word cut test — kept.
ENTRY_TEXT = (
    "There is a glass of water at your elbow. "
    "You have not touched it since the third text, and the night is long. "
    "You read on. "
    "Four hundred voices, and you gave each one the same unhurried room. "
    "Thank you for the room. "
    "The water is still cold. "
    "It will keep."
)


def main() -> None:
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 1000, "entry must be 1-1000 characters"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local run without a mounted /output (the sandbox mounts it).
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
