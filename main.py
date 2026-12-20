"""One Line: The Worst Advice You Ever Actually Followed.

Writes one confessional line (at most 140 characters) to
/output/entry.txt: the worst advice the writer followed. A podcast
said say yes to everything; a year of yeses turned a stranger into
a best-man duty, twin godchildren, and an emergency-contact listing
-- the damage escalates in three concrete beats and lands on the
last, most permanent one.
"""

import os

# The confession line: 129 characters, inside the 1-140 character gate.
LINE = (
    "'Say yes to everything,' said a podcast; a year later I'm a "
    "stranger's best man, his twins' godfather, and his emergency contact."
)


def check_line(text):
    """Gate conditions: UTF-8 text of 1 to 140 characters, not only space.

    The judge reads exactly this one line, so it must also name the
    advice and its giver before the damage lands in the final clause.
    """
    assert 1 <= len(text) <= 140, len(text)
    assert text.strip()
    assert "\n" not in text
    assert "said a podcast" in text
    # Three escalating beats, in order: wedding, twins, emergency contact.
    beats = [text.index(word) for word in ("best man", "godfather", "emergency contact")]
    assert beats == sorted(beats)
    assert text.endswith("emergency contact.")
    return text


def main():
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
