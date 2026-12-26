import pandas as pd

meta = pd.read_csv("results/metadata_final.csv")
columns = {}

for row in meta.itertuples():
    df = pd.read_csv(f"data/counts/{row.file_id}.tsv",
                     sep="\t", comment="#")
    df = df[df["gene_id"].str.startswith("ENSG")]
    df = df[df["gene_type"] == "protein_coding"]
    columns[row.patient_id] = df.set_index("gene_id")["unstranded"]

counts = pd.DataFrame(columns)
print("Genes x patients:", counts.shape)
print("Missing values:", counts.isna().sum().sum())
counts.to_csv("data/count_matrix.csv")
