# File Organiser Automation Script

## Project description
A Python command-line tool that sorts files in one folder into subfolders based on file extensions. It uses only Python's standard library.

## Features
- Sorts images, documents, videos, audio, code, and archive files.
- Places unknown extensions in `Others`.
- Provides a `--dry-run` preview that does not move files.
- Logs successful moves and errors.
- Avoids overwriting duplicate filenames by adding a number, such as `photo_1.jpg`.
- Skips subfolders and symbolic links; it does not recursively process nested folders.

## Requirements
- Python 3.10 or newer (no third-party packages required).

## Project structure
```text
File-Organiser-Automation/
├── organizer.py
├── check.py
├── README.md
├── organizer.log
├── sample_logs/
│   └── sample-organizer.log
└── Practice_Folder/
    ├── sample_photo.jpg
    ├── sample_document.pdf
    ├── sample_video.mp4
    ├── sample_audio.mp3
    ├── sample_code.py
    └── sample_unknown.xyz
```

The files in `Practice_Folder` are harmless sample placeholders for testing; they are not real media or documents.

## Run in VS Code (Windows PowerShell)
Open this folder in VS Code, then choose **Terminal → New Terminal**.

1. Check Python:
   ```powershell
   python --version
   ```
2. Preview first (recommended):
   ```powershell
   python organizer.py Practice_Folder --dry-run
   ```
3. If the preview looks correct, organize the sample folder:
   ```powershell
   python organizer.py Practice_Folder
   ```
4. Open `organizer.log` to review the results.

To choose another folder, pass its path in quotes:
```powershell
python organizer.py "C:\Users\YourName\Downloads\My Test Folder" --dry-run
```

Then, after checking the preview:
```powershell
python organizer.py "C:\Users\YourName\Downloads\My Test Folder"
```

## Safety
- Start with the included `Practice_Folder`, not your Desktop, Downloads, or Documents.
- Always run `--dry-run` before a live run.
- Keep a backup of important files.
- The script moves files; it does not copy them.
- It only checks files directly inside the selected folder, not files inside nested folders.
- Do not run it on system folders or your entire user profile.

## Testing
Run the included checks:
```powershell
python check.py
```

## How it works
- `pathlib` reads and constructs file paths.
- `shutil.move` moves each file.
- `logging` records operations and errors.
- `argparse` handles command-line arguments.

## Conclusion
This project demonstrates practical file handling and automation using Python's standard library.
