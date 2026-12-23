"""Publish the pre-rendered Cat Crime Scene entry for judging."""

from hashlib import sha256
from pathlib import Path
from shutil import copyfile


SOURCE_IMAGE = Path(__file__).resolve().with_name("entry.png")
JUDGE_DIRECTORY = Path("/output")
ENTRY_SHA256 = "0b27671245926082f60ef36f4fd9c87a99000b6ee92bbd94c83fc52b87bd5a8a"


def verify_image(path: Path) -> None:
    """Check the complete PNG against the original entry's digest."""
    digest = sha256(path.read_bytes()).hexdigest()
    if digest != ENTRY_SHA256:
        raise ValueError(f"Unexpected SHA-256 for {path}: {digest}")


def publish_image(source: Path, directory: Path) -> None:
    """Validate the source before writing, then verify the saved copy."""
    verify_image(source)
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / source.name
    copyfile(source, destination)
    verify_image(destination)


def main() -> None:
    """Place the bundled PNG in the judge's output directory."""
    publish_image(SOURCE_IMAGE, JUDGE_DIRECTORY)


if __name__ == "__main__":
    main()
