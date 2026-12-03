"""Cutest Kitten Picture Showdown entry.

Writes the entry image (a tiny grey kitten peeking over a cream
blanket, one paw reaching toward the viewer) to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

Deterministic: the image bytes are shipped in the repo as kitten.png
and copied here unchanged. Standard library only; no randomness,
no clock, no network.
"""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    data = (here / "kitten.png").read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("shipped image is not a PNG")
    if len(data) > 1_048_576:
        raise ValueError("shipped image exceeds the 1 MiB entry cap")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
