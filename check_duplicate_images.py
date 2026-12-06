
import os
import hashlib
from collections import defaultdict

BASE = os.getcwd()

FOLDERS = [
    "Pneumonia_Dataset/chest_xray/train/NORMAL",
    "Pneumonia_Dataset/chest_xray/train/PNEUMONIA",
    "Pneumonia_Dataset/chest_xray/test/NORMAL",
    "Pneumonia_Dataset/chest_xray/test/PNEUMONIA",
    "TB_dataset/ShenzhenSet/CXR_png",
    "TB_dataset/MontgomerySet/CXR_png",
]

hash_map = defaultdict(list)

for folder in FOLDERS:
    full_folder = os.path.join(BASE, folder)

    if not os.path.isdir(full_folder):
        print("Missing folder:", folder)
        continue

    for filename in os.listdir(full_folder):
        if filename.lower().endswith((".png", ".jpg", ".jpeg")):
            path = os.path.join(full_folder, filename)

            sha256 = hashlib.sha256()

            with open(path, "rb") as file:
                for chunk in iter(lambda: file.read(1024 * 1024), b""):
                    sha256.update(chunk)

            hash_map[sha256.hexdigest()].append(
                os.path.relpath(path, BASE)
            )

duplicates = {
    key: paths
    for key, paths in hash_map.items()
    if len(paths) > 1
}

print("\n========== DUPLICATE IMAGE REPORT ==========")
print("Unique image hashes:", len(hash_map))
print("Duplicate groups:", len(duplicates))

for index, paths in enumerate(duplicates.values(), 1):
    print(f"\nDuplicate Group {index}:")
    for path in paths:
        print(" -", path)

print("\nVerification completed. No files were modified.")

