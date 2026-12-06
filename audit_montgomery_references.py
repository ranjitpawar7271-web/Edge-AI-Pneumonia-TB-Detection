
import os
import re

folder = "TB_dataset/MontgomerySet/ClinicalReadings"

patterns = [
    r"same pt",
    r"same patient",
    r"prior view",
    r"previous view",
    r"previous film",
    r"prior film",
    r"comparison",
    r"follow.?up",
    r"same as",
    r"unchanged",
]

print("=" * 70)
print("MONTGOMERY PATIENT REFERENCE AUDIT")
print("=" * 70)

count = 0

for filename in sorted(os.listdir(folder)):

    if not filename.lower().endswith(".txt"):
        continue

    path = os.path.join(folder, filename)

    with open(path, encoding="utf-8", errors="ignore") as f:
        content = f.read().strip()

    if any(re.search(p, content, re.I) for p in patterns):
        print("\nFILE:", filename)
        print("REPORT:", content.replace("\n", " "))
        count += 1

print("\nTotal reports requiring relationship review:", count)
print("No original files were modified.")
