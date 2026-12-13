"""One Image: The Cat Is Innocent.

A chubby orange tabby sits in perfect, serene innocence -- eyes closed,
paws neatly together, chin raised -- directly on top of the birthday cake
it has just squashed flat. Pink frosting oozes out in a ring around it,
the cherry ended up balanced on its head, frosting smears its tail tip,
and one tilted candle is still lit. One clue, no caption: the cat sat on
the cake and is pretending nothing happened.

The entry image ships beside this file as art.png (1024x1024 PNG, under
the 1 MiB gate). Running this program copies it to /output/entry.png,
the path the harness reads.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "art.png")
    # Fail loudly rather than ship a broken entry: the gate wants a whole
    # PNG of at most 1 MiB at 1024x1024, and art.png is built to that.
    with open(source, "rb") as fh:
        header = fh.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "art.png is not a PNG"
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    assert (width, height) == (1024, 1024), f"art.png is {width}x{height}"
    assert os.path.getsize(source) <= 1024 * 1024, "art.png over 1 MiB"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
