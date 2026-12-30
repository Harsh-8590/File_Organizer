# File Organizer

A Python-based File Organizer that automatically organizes files into different folders based on their file extensions.

The program uses Python's `pathlib` and `shutil` modules to identify and move files. It also provides an Undo feature using JSON to restore previously organized files.

## Features

- Ask the user to enter a folder path.
- Automatically organize files based on their extensions.
- Create separate folders for Images, Documents, Videos, and Others.
- Use a dictionary to map file extensions to folder names.
- Skip subfolders while organizing.
- Prevent overwriting files with the same name.
- Handle invalid folder paths and file operation errors.
- Display the total number of moved files.
- Save file movement history in a JSON file.
- Undo the last organizing operation.
- Support multiple organizing and undo operations.

## Folder Categories

| Folder | File Extensions |
|---|---|
| Images | JPG, JPEG, PNG, GIF, WEBP, BMP, SVG |
| Documents | PDF, DOC, DOCX, TXT, XLS, XLSX, CSV, PPT, PPTX |
| Videos | MP4, MKV, AVI, MOV, WMV, WEBM |
| Others | All remaining file types |

## How the Project Works

Suppose you have a folder named `Test` containing different types of files.

**Before organizing:**

```text
Test/
│
├── photo.jpg
├── logo.png
├── resume.pdf
├── notes.txt
├── video.mp4
├── movie.mkv
├── song.mp3
└── data.zip
```

After running the File Organizer, the files are automatically moved into their respective folders.

**After organizing:**

```text
Test/
│
├── Images/
│   ├── photo.jpg
│   └── logo.png
│
├── Documents/
│   ├── resume.pdf
│   └── notes.txt
│
├── Videos/
│   ├── video.mp4
│   └── movie.mkv
│
└── Others/
    ├── song.mp3
    └── data.zip
```

The program checks each file extension and moves the file into the appropriate folder.

## Technologies Used

- Python
- pathlib
- shutil
- os
- json
- Dictionaries

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python file_organizer.py
```

5. Enter the folder path you want to organize.
6. Select an option from the menu.

## Menu Options

```text
========== FILE ORGANIZER ==========

1. Organize Files
2. Undo Last Organizing
3. Exit

====================================
```

- **Option 1:** Organizes files into different folders.
- **Option 2:** Restores files from the last organizing operation.
- **Option 3:** Exits the program.

## Example Output

```text
========== FILE ORGANIZER ==========

1. Organize Files
2. Undo Last Organizing
3. Exit

====================================

Enter your choice: 1

Enter folder path: C:\Users\YourName\Desktop\Test

Moved: photo.jpg -> Images
Moved: resume.pdf -> Documents
Moved: video.mp4 -> Videos
Moved: song.mp3 -> Others

========== SUMMARY ==========
Moved 4 files
```

## Undo Feature

The program stores file movement information in a JSON file named `file_organizer_log.json`.

When the user selects the Undo option:

- Previously moved files are restored to their original locations.
- Empty category folders created during that operation are removed.
- The program supports undoing multiple organizing operations, one at a time.
- Files are not overwritten during restoration.

## Important Note

- Test the program on a copy of a folder containing sample files.
- Do not initially test it on your real Downloads or important folders.
- Existing files are not overwritten.
- Keep the JSON history file to use the Undo feature.
- Do not manually modify the history file.

## Learning Outcomes

- Working with files and directories using pathlib.
- Moving files using shutil.
- Using dictionaries for file categorization.
- Handling file and folder errors.
- Reading and writing JSON files.
- Implementing an Undo mechanism using saved history.

## Author

**Harsh Kuhikar**

GitHub: https://github.com/Harsh-8590
