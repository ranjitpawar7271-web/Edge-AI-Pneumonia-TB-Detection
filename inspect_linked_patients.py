
import os

folder = "TB_dataset/MontgomerySet/ClinicalReadings"

files_to_check = [
    "MCUCXR_0113_1.txt",
    "MCUCXR_0117_1.txt",
    "MCUCXR_0162_1.txt",
    "MCUCXR_0166_1.txt",
    "MCUCXR_0170_1.txt",
    "MCUCXR_0173_1.txt",
    "MCUCXR_0311_1.txt",
    "MCUCXR_0313_1.txt",
    "MCUCXR_0316_1.txt",
]

for filename in files_to_check:
    path = os.path.join(folder, filename)

    print("\n" + "=" * 55)
    print(filename)

    if not os.path.exists(path):
        print("File not found")
        continue

    with open(path, encoding="utf-8", errors="ignore") as f:
        print(f.read())
