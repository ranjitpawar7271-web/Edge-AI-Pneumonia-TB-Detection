
import os
import csv

DATASETS = {
    "Shenzhen": "TB_dataset/ShenzhenSet/ClinicalReadings",
    "Montgomery": "TB_dataset/MontgomerySet/ClinicalReadings",
}

output_file = "flagged_tb_reports.csv"

with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Dataset", "Filename", "Clinical_Reading"])

    for dataset, folder in DATASETS.items():
        print(f"\nChecking {dataset}...")

        for filename in sorted(os.listdir(folder)):
            if not filename.lower().endswith(".txt"):
                continue

            path = os.path.join(folder, filename)

            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read().strip()

            # Export all abnormal (_1) reports for inspection.
            if filename.endswith("_1.txt"):
                writer.writerow([dataset, filename, content])

print("\nReport created:", output_file)
print("Original clinical readings were not modified.")
