
import os
from collections import Counter
import cv2

BASE = os.getcwd()

DATASETS = {
    "Pneumonia NORMAL": "Pneumonia_Dataset/chest_xray/train/NORMAL",
    "Pneumonia PNEUMONIA": "Pneumonia_Dataset/chest_xray/train/PNEUMONIA",
    "Pneumonia TEST NORMAL": "Pneumonia_Dataset/chest_xray/test/NORMAL",
    "Pneumonia TEST PNEUMONIA": "Pneumonia_Dataset/chest_xray/test/PNEUMONIA",
    "Shenzhen TB": "TB_dataset/ShenzhenSet/CXR_png",
    "Montgomery TB": "TB_dataset/MontgomerySet/CXR_png",
}

VALID_EXTENSIONS = (".png", ".jpg", ".jpeg", ".bmp")

print("=" * 60)
print("FINAL YEAR PROJECT - DATASET VERIFICATION")
print("=" * 60)

total_images = 0

for name, relative_path in DATASETS.items():
    folder = os.path.join(BASE, relative_path)

    print(f"\n{name}")
    print("-" * 40)

    if not os.path.isdir(folder):
        print("STATUS: FOLDER NOT FOUND")
        continue

    files = [
        f for f in os.listdir(folder)
        if f.lower().endswith(VALID_EXTENSIONS)
    ]

    readable = 0
    unreadable = 0
    extensions = Counter()

    for filename in files:
        path = os.path.join(folder, filename)
        extensions[os.path.splitext(filename)[1].lower()] += 1

        image = cv2.imread(path)
        if image is not None:
            readable += 1
        else:
            unreadable += 1

    total_images += len(files)

    print("Images found:", len(files))
    print("Readable:", readable)
    print("Unreadable:", unreadable)
    print("Extensions:", dict(extensions))
    print("STATUS:", "OK" if unreadable == 0 else "CHECK REQUIRED")

print("\n" + "=" * 60)
print("TOTAL IMAGES FOUND:", total_images)
print("Verification completed. No files were modified.")
print("=" * 60)

