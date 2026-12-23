import os
from pathlib import Path


ENTRY = "3 a.m., foot of the bed. I only bit the big toe you left out for me."


if __name__ == "__main__":
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
