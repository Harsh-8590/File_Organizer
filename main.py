
import json
import shutil
import os
from pathlib import Path

FILE_TYPES = {
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".webp": "Images",
    ".bmp": "Images",
    ".svg": "Images",

    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".xls": "Documents",
    ".xlsx": "Documents",
    ".csv": "Documents",
    ".ppt": "Documents",
    ".pptx": "Documents",

    ".mp4": "Videos",
    ".mkv": "Videos",
    ".avi": "Videos",
    ".mov": "Videos",
    ".wmv": "Videos",
    ".webm": "Videos"
}

SCRIPT_FILE = Path(__file__).resolve()
LOG_FILE = SCRIPT_FILE.parent / "file_organizer_log.json"



def load_history():

    if not LOG_FILE.exists():
        return []

    try:
        with open(LOG_FILE, "r") as file:
            history = json.load(file)

        if not isinstance(history, list):
            raise ValueError("History must be a list.")

        for batch in history:

            if not isinstance(batch, dict):
                raise ValueError("Invalid batch.")

            if not isinstance(batch.get("moves"), list):
                raise ValueError("Invalid moves.")

            if not isinstance(batch.get("created_folders"), list):
                raise ValueError("Invalid folders.")

            for entry in batch["moves"]:

                if (
                    not isinstance(entry, dict)
                    or not isinstance(entry.get("original"), str)
                    or not isinstance(entry.get("moved"), str)
                ):
                    raise ValueError("Invalid move entry.")

            if not all(
                isinstance(folder, str)
                for folder in batch["created_folders"]
            ):
                raise ValueError("Invalid folder entry.")

        return history

    except (json.JSONDecodeError, OSError, ValueError) as e:

        print(f"History file error: {e}")
        print("Please check the JSON history file.")
        return None


def save_history(history):

    temp_file = LOG_FILE.with_name(LOG_FILE.name + ".tmp")

    try:

        if not history:

            if LOG_FILE.exists():
                LOG_FILE.unlink()

            return True

        with open(temp_file, "w") as file:
            json.dump(history, file, indent=4)

        os.replace(temp_file, LOG_FILE)

        return True

    except OSError as e:

        print(f"Could not save history: {e}")

        try:
            if temp_file.exists():
                temp_file.unlink()
        except OSError:
            pass

        return False



def remove_empty_folders(folders):

    for folder in folders:

        path = Path(folder)

        try:

            if path.is_dir() and not any(path.iterdir()):
                path.rmdir()

        except OSError:
            pass


def organize_files():

    folder = input("Enter folder path: ").strip().strip('"')

    if not folder:
        print("Folder path cannot be empty!")
        return

    folder_path = Path(folder).expanduser()

    if not folder_path.is_dir():
        print("Invalid folder path!")
        return

    folder_path = folder_path.resolve()

    history = load_history()

    if history is None:
        return

    moved_files = 0

    batch = {
        "moves": [],
        "created_folders": []
    }

    try:
        items = list(folder_path.iterdir())

    except OSError as e:
        print(f"Cannot access folder: {e}")
        return

    for item in items:

        if not item.is_file():
            continue

        if item.name.startswith(".") or item.name.lower() == "desktop.ini":
            continue

        if item.resolve() in (SCRIPT_FILE, LOG_FILE):
            continue

        extension = item.suffix.lower()

        category = FILE_TYPES.get(extension, "Others")

        category_path = folder_path / category

        if not category_path.exists():

            try:
                category_path.mkdir()
                batch["created_folders"].append(str(category_path))

            except OSError as e:
                print(f"Cannot create {category}: {e}")
                continue

        if not category_path.is_dir():
            print(f"Skipped: {item.name} (destination is not a folder)")
            continue

        new_path = category_path / item.name

        if new_path.exists() or new_path.is_symlink():

            print(f"Skipped: {item.name} (already exists)")
            continue

        try:

            shutil.move(str(item), str(new_path))

        except OSError as e:

            print(f"Failed to move {item.name}: {e}")
            continue

        # Record successful movement
        batch["moves"].append({
            "original": str(item),
            "moved": str(new_path)
        })

        moved_files += 1

        print(f"Moved: {item.name} -> {category}")

    if batch["moves"]:

        history.append(batch)

        if not save_history(history):

            print("History could not be saved.")
            print("Attempting to restore moved files...")

            for entry in reversed(batch["moves"]):

                original = Path(entry["original"])
                moved = Path(entry["moved"])

                try:

                    if moved.exists() and not original.exists():
                        shutil.move(str(moved), str(original))

                except OSError as e:
                    print(f"Rollback failed: {e}")

            remove_empty_folders(batch["created_folders"])
            return

    else:

        remove_empty_folders(batch["created_folders"])

    print("\n========== SUMMARY ==========")
    print(f"Moved {moved_files} files")



def undo_organizing():

    history = load_history()

    if history is None:
        return

    if not history:
        print("Nothing to undo!")
        return

    batch = history.pop()

    restored = 0
    failed = []

    for entry in reversed(batch["moves"]):

        original = Path(entry["original"])
        moved = Path(entry["moved"])

        if not moved.exists():

            print(f"Cannot restore: {moved.name} not found")
            failed.append(entry)
            continue

        if original.exists():

            print(f"Skipped: {original.name} already exists")
            failed.append(entry)
            continue

        try:

            shutil.move(str(moved), str(original))

            restored += 1

            print(f"Restored: {original.name}")

        except OSError as e:

            print(f"Failed to restore {moved.name}: {e}")
            failed.append(entry)

    remove_empty_folders(batch["created_folders"])

    if failed:

        batch["moves"] = list(reversed(failed))
        history.append(batch)

    save_history(history)

    print("\n========== UNDO SUMMARY ==========")
    print(f"Restored {restored} files")



def menu():

    while True:

        print("""
========== FILE ORGANIZER ==========

1. Organize Files
2. Undo Last Organizing
3. Exit

""")

        choice = input("Enter your choice: ").strip()

        match choice:

            case "1":
                organize_files()

            case "2":
                undo_organizing()

            case "3":
                print("Goodbye!")
                break

            case _:
                print("Please enter 1, 2 or 3.")



if __name__ == "__main__":
    menu()
