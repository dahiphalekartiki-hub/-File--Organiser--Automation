import argparse
import logging
import shutil
from pathlib import Path

FILE_CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".tiff"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx", ".csv"},
    "Videos": {".mp4", ".mkv", ".avi", ".mov", ".wmv"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".ogg"},
    "Code": {".py", ".java", ".cpp", ".c", ".html", ".css", ".js", ".php", ".sql"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
}


def setup_logger(log_file: Path) -> logging.Logger:
    """Create a logger that writes to both a file and the terminal."""
    logger = logging.getLogger("file_organizer")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    logger.propagate = False

    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setFormatter(formatter)
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    return logger


def get_category(file_path: Path) -> str:
    """Return the folder name for a file based on its extension."""
    extension = file_path.suffix.lower()
    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"


def unique_destination(destination: Path, reserved: set[Path]) -> Path:
    """Choose a destination that does not overwrite an existing file."""
    if not destination.exists() and destination not in reserved:
        return destination

    parent = destination.parent
    stem = destination.stem
    suffix = destination.suffix
    counter = 1

    while True:
        candidate = parent / f"{stem}_{counter}{suffix}"
        if not candidate.exists() and candidate not in reserved:
            return candidate
        counter += 1


def organize_folder(folder_path: str | Path, dry_run: bool = False,
                    logger: logging.Logger | None = None) -> tuple[int, int, int]:
    """Organize files directly inside folder_path. Does not recurse into subfolders."""
    folder = Path(folder_path).expanduser().resolve()

    if not folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder}")
    if not folder.is_dir():
        raise NotADirectoryError(f"Not a directory: {folder}")
    if folder == Path.home().resolve():
        raise ValueError("For safety, do not organize your home folder.")

    if logger is None:
        logger = logging.getLogger("file_organizer")
        if not logger.handlers:
            logger.addHandler(logging.NullHandler())

    logger.info("Starting %s", "DRY RUN" if dry_run else "LIVE organization")
    logger.info("Source folder: %s", folder)

    moved_count = 0
    preview_count = 0
    error_count = 0
    reserved: set[Path] = set()

    # Snapshot the source files so newly created category folders are not processed.
    for file_path in sorted(folder.iterdir(), key=lambda p: p.name.lower()):
        try:
            if file_path.is_symlink() or not file_path.is_file():
                continue

            category = get_category(file_path)
            destination_folder = folder / category
            destination = unique_destination(
                destination_folder / file_path.name, reserved
            )
            reserved.add(destination)

            if dry_run:
                logger.info("DRY RUN: Would move %s -> %s", file_path, destination)
                preview_count += 1
            else:
                destination_folder.mkdir(parents=True, exist_ok=True)
                shutil.move(str(file_path), str(destination))
                logger.info("MOVED: %s -> %s", file_path, destination)
                moved_count += 1

        except (OSError, shutil.Error) as error:
            error_count += 1
            logger.exception("ERROR processing %s: %s", file_path, error)

    logger.info(
        "Finished. Moved=%d, Previewed=%d, Errors=%d",
        moved_count, preview_count, error_count
    )
    return moved_count, preview_count, error_count


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Organize files in a folder by file extension."
    )
    parser.add_argument("folder", help="Folder whose files should be organized")
    parser.add_argument(
        "--dry-run", action="store_true",
        help="Show planned moves without changing any files"
    )
    parser.add_argument(
        "--log-file", default=str(Path(__file__).resolve().parent / "organizer.log"),
        help="Log file path (default: organizer.log beside this script)"
    )
    args = parser.parse_args()

    log_path = Path(args.log_file).expanduser().resolve()
    try:
        log_path.parent.mkdir(parents=True, exist_ok=True)
        logger = setup_logger(log_path)
        organize_folder(args.folder, dry_run=args.dry_run, logger=logger)
    except (OSError, ValueError) as error:
        print(f"Error: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
