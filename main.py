"""It Was the Mouse — one-frame picture entry.

Writes the bundled 1024x1024 artwork (art.png, beside this file) to
entry.png inside $MAKEFUN_OUTPUT_DIR, byte for byte.
"""

import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "art.png"), "rb") as fh:
        data = fh.read()
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    with open(out, "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
