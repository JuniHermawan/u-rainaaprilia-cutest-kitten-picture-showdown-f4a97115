"""Cutest Kitten Picture Showdown entry.

Writes the entry image (a tiny grey kitten peeking over a cream
blanket, one paw reaching toward the viewer) to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

Deterministic: the image bytes are shipped in the repo as image.b64
and decoded here. Standard library only; no randomness, no clock,
no network.
"""

import base64
import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    data = base64.b64decode((here / "image.b64").read_text(encoding="ascii"))
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("embedded image is not a PNG")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
