import pandas as pd

patients = set(pd.read_csv("results/diagnosis_samples.csv")["patient_id"])

tables = []
for name in ["discovery", "validation"]:
    df = pd.read_excel(f"data/{name}.xlsx")
    df.columns = df.columns.str.strip()
    df["cohort"] = name
    tables.append(df)

clin = pd.concat(tables, ignore_index=True)
clin = clin[clin["TARGET USI"].isin(patients)]

print("Rows:", len(clin))
print("Unique patients:", clin["TARGET USI"].nunique())
for col in ["Cell of Origin", "First Event"]:
    print()
    print(clin.groupby("cohort")[col].value_counts(dropna=False))

clin.to_csv("results/clinical_matched.csv", index=False)

