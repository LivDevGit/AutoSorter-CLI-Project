#!/usr/bin/env python3

"""
AutoSorter CLI - Organize your cluttered folders automatically.
This script scans a directory and moves files to designated folders based on their extension.
"""

import os
import shutil
import argparse
from pathlib import Path



HOME = Path.home()

CATEGORIES = {
    "Images": {
        "extensions": ['.jpg', '.jpeg', '.png', '.gif', '.svg', '.webp'],
        "dest": HOME / "Pictures" / "Organized_Images"
    },
    "PDFs": {
        "extensions": ['.pdf'],
        "dest": HOME / "Documents" / "PDFs"
    },
    "Word_Docs": {
        "extensions": ['.doc', '.docx', '.odt', '.txt'],
        "dest": HOME / "Documents" / "Word_Docs"
    },
    "Archives": {
        "extensions": ['.zip', '.rar', '.tar', '.gz', '.7z'],
        "dest": HOME / "Downloads" / "Archives"
    },
    "Executables": {
        "extensions": ['.deb', '.AppImage', '.exe', '.sh'],
        "dest": HOME / "Downloads" / "Executables"
    }
}

def organize_folder(source_path):

    if not source_path.exists() or not source_path.is_dir():
        print(f"❌ Error: The directory '{source_path}' does not exist.")
        return

    print(f"📂 Scanning '{source_path}'...\n")
    moved_count = 0


    for file_path in source_path.iterdir():

        if file_path.is_dir():
            continue

        file_ext = file_path.suffix.lower() 
        

        for category, info in CATEGORIES.items():
            if file_ext in info["extensions"]:
                dest_dir = info["dest"]
                
                dest_dir.mkdir(parents=True, exist_ok=True)
                
                new_file_path = dest_dir / file_path.name
                
                shutil.move(str(file_path), str(new_file_path))
                print(f"✅ Moved: {file_path.name} -> {category}")
                moved_count += 1
                break

    print(f"\n🎉 Done! Successfully organized {moved_count} files.")

if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="AutoSorter CLI - Organize files by extension.")
    

    parser.add_argument(
        "-s", "--source", 
        type=str, 
        default=str(HOME / "Downloads"),
        help="The source folder to organize (default: ~/Downloads)"
    )
    
    args = parser.parse_args()
    source_folder = Path(args.source)
    
    organize_folder(source_folder)
