import pandas as pd

patients = set(pd.read_csv("results/diagnosis_samples.csv")["patient_id"])

tables = []
for name in ["discovery", "validation"]:
    df = pd.read_excel(f"data/{name}.xlsx",
                       keep_default_na=False, na_values=[""])
    df.columns = df.columns.str.strip()
    df["cohort"] = name
    tables.append(df)

clin = pd.concat(tables, ignore_index=True)
clin = clin[clin["TARGET USI"].isin(patients)]
clin = clin[clin["Cell of Origin"].isin(["B-Precursor", "B Cell ALL"])]
clin = clin.drop_duplicates("TARGET USI")

print("B-ALL patients:", len(clin))
print(clin["First Event"].value_counts(dropna=False))

clin.to_csv("results/ball_clinical.csv", index=False)
