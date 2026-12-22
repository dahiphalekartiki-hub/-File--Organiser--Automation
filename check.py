"""Basic automated tests for the File Organiser project."""
import tempfile
from pathlib import Path
from organizer import organize_folder


def main():
    with tempfile.TemporaryDirectory() as temporary_directory:
        root = Path(temporary_directory)
        (root / "picture.JPG").write_text("sample")
        (root / "notes.pdf").write_text("sample")
        (root / "mystery.xyz").write_text("sample")

        # Dry run must leave original files in place.
        moved, previewed, errors = organize_folder(root, dry_run=True)
        assert moved == 0 and previewed == 3 and errors == 0
        assert (root / "picture.JPG").exists()

        # Live run must sort files into the expected folders.
        moved, previewed, errors = organize_folder(root, dry_run=False)
        assert moved == 3 and previewed == 0 and errors == 0
        assert (root / "Images" / "picture.JPG").exists()
        assert (root / "Documents" / "notes.pdf").exists()
        assert (root / "Others" / "mystery.xyz").exists()

    print("All checks passed!")


if __name__ == "__main__":
    main()
