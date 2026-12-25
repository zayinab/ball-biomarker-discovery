import csv
from collections import Counter

with open("results/sample_list.csv") as f:
    rows = list(csv.DictReader(f))

diagnosis = [r for r in rows
             if r["sample_type"] == "Primary Blood Derived Cancer - Bone Marrow"]

counts = Counter(r["patient_id"] for r in diagnosis)
repeated = {p: n for p, n in counts.items() if n > 1}

print("Diagnosis marrow files:", len(diagnosis))
print("Unique patients:", len(counts))
print("Patients with more than one file:", len(repeated))

with open("results/diagnosis_samples.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(diagnosis)
