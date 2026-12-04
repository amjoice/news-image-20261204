"""Deliver the pre-rendered news image to the grading output folder.

The entry image ships alongside this script in the repository root.
When the grader runs the bot, that root is mounted read-only, so the
image is copied byte-for-byte into /output/entry.png where the
scoring step expects to find it.
"""

from pathlib import Path
import shutil
import sys


def locate_source_image() -> Path:
    """Return the path of entry.png sitting next to this script."""
    script_dir = Path(__file__).resolve().parent
    return script_dir / "entry.png"


def publish_image(source: Path, target: Path) -> None:
    """Copy the image bytes to the destination, creating folders first."""
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)


def main() -> int:
    source_path = locate_source_image()
    if not source_path.is_file():
        print(f"missing source image: {source_path}", file=sys.stderr)
        return 1

    destination_path = Path("/output") / "entry.png"
    publish_image(source_path, destination_path)
    print(f"wrote {destination_path} ({destination_path.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
