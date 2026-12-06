
from pathlib import Path
import cv2

DATASET_FOLDERS = [
    Path("Pneumonia_Dataset/chest_xray"),
    Path("TB_dataset/ShenzhenSet/CXR_png"),
    Path("TB_dataset/MontgomerySet/CXR_png"),
]

total = 0
valid = 0
invalid_files = []

for folder in DATASET_FOLDERS:
    print(f"\n===== {folder} =====")

    if not folder.exists():
        print("Folder not found!")
        continue

    image_count = 0
    valid_count = 0

    for path in folder.rglob("*"):
        if not path.is_file():
            continue

        if path.suffix.lower() not in [".jpg", ".jpeg", ".png"]:
            continue

        image_count += 1
        total += 1

        image = cv2.imread(str(path))

        if image is None:
            invalid_files.append(str(path))
        else:
            valid_count += 1
            valid += 1

    print("Images found:", image_count)
    print("Readable images:", valid_count)
    print("Unreadable images:", image_count - valid_count)

print("\n========== FINAL SUMMARY ==========")
print("Total images:", total)
print("Readable images:", valid)
print("Unreadable images:", len(invalid_files))

if invalid_files:
    print("\nUnreadable files:")
    for path in invalid_files:
        print(path)
