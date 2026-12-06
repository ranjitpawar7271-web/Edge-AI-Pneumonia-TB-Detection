
import os
import csv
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
        continue

    for filename in os.listdir(full_folder):
        if not filename.lower().endswith((".png", ".jpg", ".jpeg")):
            continue

        path = os.path.join(full_folder, filename)

        sha = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(1024 * 1024), b""):
                sha.update(chunk)

        hash_map[sha.hexdigest()].append(os.path.relpath(path, BASE))

output = "duplicate_report.csv"

with open(output, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["SHA256", "File_Path", "Duplicate_Count"])

    for digest, paths in hash_map.items():
        if len(paths) > 1:
            for path in paths:
                writer.writerow([digest, path, len(paths)])

print("Duplicate report saved:", output)
print("Duplicate groups:", sum(len(v) > 1 for v in hash_map.values()))
print("Original images were not modified.")
