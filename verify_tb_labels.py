
import os
import re
from collections import Counter

BASE = os.getcwd()

DATASETS = {
    "Shenzhen": "TB_dataset/ShenzhenSet/ClinicalReadings",
    "Montgomery": "TB_dataset/MontgomerySet/ClinicalReadings",
}

print("=" * 65)
print("TUBERCULOSIS CLINICAL LABEL AUDIT")
print("=" * 65)

for dataset, folder in DATASETS.items():
    print(f"\n{dataset} Dataset")
    print("-" * 45)

    if not os.path.isdir(folder):
        print("Clinical readings folder not found:", folder)
        continue

    counts = Counter()
    review_files = []

    for filename in sorted(os.listdir(folder)):
        if not filename.lower().endswith(".txt"):
            continue

        path = os.path.join(folder, filename)

        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read().lower()

        if re.search(r"\b(normal|normale)\b", text):
            label = "NORMAL"
        elif re.search(
            r"\b(pneumonia|pneumonic|ntm|uncertain|indeterminate)\b",
            text
        ):
            label = "REVIEW_REQUIRED"
        elif re.search(
            r"\b(tuberculosis|tuberculous|ptb|tb)\b",
            text
        ):
            label = "TB_RELATED"
        else:
            label = "REVIEW_REQUIRED"

        counts[label] += 1

        if label == "REVIEW_REQUIRED":
            review_files.append(filename)

    print("Total clinical readings:", sum(counts.values()))
    print("Normal:", counts["NORMAL"])
    print("TB related:", counts["TB_RELATED"])
    print("Review required:", counts["REVIEW_REQUIRED"])

    print("\nFiles requiring manual review:")
    for filename in review_files:
        print("-", filename)

print("\nAudit completed. No files were modified.")
