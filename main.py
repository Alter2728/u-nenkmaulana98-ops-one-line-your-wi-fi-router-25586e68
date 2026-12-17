"""One Line: Your Wi-Fi Router Finally Confesses -- a make.fun bounty entry.

Writes one single line to entry.txt in the output directory
(1-280 characters, the bounty gate). The identical bytes are written
on every run.

The confession is specific and deadpan: the router is not dying at
the worst moment, it is faking its own death at a precise nightly
time, 11:47, to escape buffering a film its owner already fell
asleep in. That is a movie-night grudge only this router would
hold, delivered deadpan in one quick sentence.
"""

import os

TEXT = (
    "I'm not broken; at 11:47 I fake my own death so the smart TV "
    "stops asking me to buffer a film you fell asleep in."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
