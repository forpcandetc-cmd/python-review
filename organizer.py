from pathlib import Path
import shutil
folder = Path("test_folder")

CATEGORIES = {
    ".jpg": "Images", ".png": "Images",
    ".pdf": "Documents", ".docx": "Documents", ".txt": "Documents",
    ".zip": "Archives", ".rar": "Archives",
}

DRY_RUN = False
counts = {}
for item in folder.iterdir():
    if not item.is_file():
        continue
    category = CATEGORIES.get(item.suffix.lower(),"Others")
    dest_folder = folder / category
    dest_folder.mkdir(exist_ok=True)
    dest = dest_folder / item.name
    if dest.exists():
        print(item.name, "already exists, skipped")
        continue
    if DRY_RUN:
        print(item.name, "->", dest)
    else:
        shutil.move(item,dest)
        print(item.name, "moved to", dest)
    counts[category] = counts.get(category, 0) + 1
    print("Report:", counts)


    

    

















































# import shutil

# counts = {}

#     counts[category] = counts.get(category, 0) + 1

# print("Report:", counts)