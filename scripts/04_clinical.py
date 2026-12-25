import urllib.request
import pandas as pd

files = {
    "discovery": "19889559-1020-4fe3-b81e-b2eaa3f5b16c",
    "validation": "c6a63e40-f4e5-4002-9b87-3e6f3b3dfab4",
    "phase1": "304aefc8-6a70-4896-9f54-2605d7e15630",
}

patients = set(pd.read_csv("results/diagnosis_samples.csv")["patient_id"])

for name, file_id in files.items():
    path = f"data/{name}.xlsx"
    df = pd.read_excel(path)
    print("\n=====", name, "=====")
    print("Rows:", len(df))
    print("Columns:", list(df.columns))
    if "TARGET USI" in df.columns:
        print("Matching our patients:", df["TARGET USI"].isin(patients).sum())
