"""Eight Arms, One Ramen Pot.

Writes the entry image to /output/entry.png: a focused octopus chef in a
red hachimaki running a busy ramen counter, every arm on a different job
(noodles, broth, scallions, chili oil, serving, wiping, bell, steamer)
under warm lantern light, with steaming bowls sliding toward the viewer.
"""

import shutil
import struct
from pathlib import Path

SOURCE = Path(__file__).with_name("entry.png")
DESTINATION = Path("/output/entry.png")
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1024 * 1024


def check_png(path: Path) -> None:
    """Fail loudly unless the image is a 1024x1024 PNG under 1 MiB."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError("entry.png is not a PNG file")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")


def main() -> None:
    check_png(SOURCE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    # Write via a sibling temp file so /output/entry.png is never partial.
    staging = DESTINATION.with_name("entry.png.tmp")
    shutil.copyfile(SOURCE, staging)
    staging.replace(DESTINATION)
    check_png(DESTINATION)
    print(f"wrote {DESTINATION} ({DESTINATION.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
