#!/usr/bin/env python3
"""organize.py — Organize files in a folder by type.

Sorts the files in a folder into subfolders by category:
    Images, Documents, Videos, Audio, Archives, Others

Usage:
    python organize.py <folder>
    python organize.py <folder> --dry-run

With --dry-run nothing is moved; it only prints what would happen.
Only files directly inside the folder are moved (subfolders are left alone).
If two files have the same name in the target folder, the moved file is
renamed (e.g. photo (1).jpg) instead of being overwritten.
"""

import argparse
import os
import shutil
import sys

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg", ".tiff"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx",
                  ".csv", ".md", ".rtf", ".odt"},
    "Videos": {".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm"},
    "Audio": {".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
}


def category_for(filename):
    """Return the category folder for a file name, or 'Others'."""
    ext = os.path.splitext(filename)[1].lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"


def unique_path(folder, filename):
    """Return a path in folder that does not exist yet (adds ' (1)' etc.)."""
    target = os.path.join(folder, filename)
    if not os.path.exists(target):
        return target
    stem, ext = os.path.splitext(filename)
    number = 1
    while True:
        candidate = os.path.join(folder, f"{stem} ({number}){ext}")
        if not os.path.exists(candidate):
            return candidate
        number += 1


def organize(folder, dry_run=False):
    """Move files in folder into category subfolders. Returns (moved, planned)."""
    if not os.path.isdir(folder):
        print(f"Error: '{folder}' is not a folder.")
        sys.exit(1)

    moved = 0
    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name)
        if not os.path.isfile(path):
            continue  # skip subfolders (including the ones we create)
        category = category_for(name)
        dest_folder = os.path.join(folder, category)
        dest = unique_path(dest_folder, name)
        if dry_run:
            print(f"Would move: {name} -> {category}/{os.path.basename(dest)}")
        else:
            os.makedirs(dest_folder, exist_ok=True)
            shutil.move(path, dest)
            print(f"Moved: {name} -> {category}/{os.path.basename(dest)}")
        moved += 1
    return moved


def main():
    parser = argparse.ArgumentParser(
        description="Organize files in a folder into subfolders by type.")
    parser.add_argument("folder", help="Folder to organize")
    parser.add_argument("--dry-run", action="store_true",
                        help="Show what would happen without moving anything")
    args = parser.parse_args()

    count = organize(args.folder, dry_run=args.dry_run)
    if count == 0:
        print("No files to organize.")
    elif args.dry_run:
        print(f"\n{count} file(s) would be moved. Run without --dry-run to do it.")
    else:
        print(f"\nDone! {count} file(s) organized.")


if __name__ == "__main__":
    main()
