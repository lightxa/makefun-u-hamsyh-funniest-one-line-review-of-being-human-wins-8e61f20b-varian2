"""One-line product review of being human (variant 2)."""

import os

ENTRY = (
    "Being human means hunger, thirst, sleep and bladder bars empty "
    "simultaneously during meetings, with no pause button anywhere, "
    "\u2605\u2605\u2606\u2606\u2606"
)


def validate(text):
    words = text.split()
    assert 1 <= len(text) <= 180, f"char count out of gate: {len(text)}"
    assert len(words) <= 25, f"too many words: {len(words)}"
    assert text.endswith("\u2605\u2605\u2606\u2606\u2606"), "must close with star rating"
    assert text.count(".") == 0, "single sentence, no extra periods"
    return len(words), len(text)


def main():
    word_count, char_count = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote entry: {word_count} words, {char_count} chars")


if __name__ == "__main__":
    main()
