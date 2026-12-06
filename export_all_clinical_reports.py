
import os
import csv

DATASETS = {
    "Shenzhen": "TB_dataset/ShenzhenSet/ClinicalReadings",
    "Montgomery": "TB_dataset/MontgomerySet/ClinicalReadings",
}

output_file = "all_clinical_reports.csv"
total = 0

with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)

    writer.writerow([
        "Dataset",
        "Filename",
        "Patient_ID",
        "Filename_Label_Suffix",
        "Clinical_Reading"
    ])

    for dataset, folder in DATASETS.items():

        print(f"\nProcessing {dataset}")

        if not os.path.isdir(folder):
            print("Folder missing:", folder)
            continue

        for filename in sorted(os.listdir(folder)):

            if not filename.lower().endswith(".txt"):
                continue

            path = os.path.join(folder, filename)

            with open(path, "r", encoding="utf-8",
                      errors="ignore") as file:
                reading = file.read().strip()

            patient_id = filename.rsplit(".", 1)[0]
            suffix = filename.rsplit("_", 1)[-1].split(".")[0]

            writer.writerow([
                dataset,
                filename,
                patient_id,
                suffix,
                reading
            ])

            total += 1

        print("Reports processed:", total)

print("\n================================")
print("Total clinical reports:", total)
print("Output:", output_file)
print("Original files were not modified.")
print("================================")
