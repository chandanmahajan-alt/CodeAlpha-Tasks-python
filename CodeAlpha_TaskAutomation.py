"""CodeAlpha Python Internship - Task 3: Task Automation

Automated task: move all .jpg files from one folder into a new folder.
Uses: os, shutil, file handling.
"""

import os
import shutil


def unique_path(folder, filename):
    """If filename already exists in folder, add _1, _2, ... so nothing is overwritten."""
    base, ext = os.path.splitext(filename)
    candidate = os.path.join(folder, filename)
    counter = 1
    while os.path.exists(candidate):
        candidate = os.path.join(folder, f"{base}_{counter}{ext}")
        counter += 1
    return candidate


def move_jpg_files(source, destination):
    """Move every .jpg/.jpeg file from source to destination. Returns number moved."""
    if not os.path.isdir(source):
        print(f"Source folder not found: {source}")
        return 0

    os.makedirs(destination, exist_ok=True)   # create the new folder if needed

    moved = 0
    for name in os.listdir(source):
        full_path = os.path.join(source, name)
        if os.path.isfile(full_path) and name.lower().endswith((".jpg", ".jpeg")):
            target = unique_path(destination, name)
            shutil.move(full_path, target)
            print(f"Moved: {name} -> {target}")
            moved += 1
    return moved


def main():
    print("=== JPG File Mover ===")
    source = input("Source folder (Enter for current folder): ").strip() or "."
    destination = input("New folder name/path [jpg_images]: ").strip() or "jpg_images"

    count = move_jpg_files(source, destination)
    if count:
        print(f"\nDone! {count} file(s) moved to '{destination}'.")
    else:
        print("\nNo .jpg files were moved.")


if __name__ == "__main__":
    main()
