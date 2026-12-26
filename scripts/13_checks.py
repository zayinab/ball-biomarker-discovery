import pandas as pd

meta = pd.read_csv("results/metadata_final.csv")
clin = pd.read_csv("results/ball_clinical.csv",
                   keep_default_na=False, na_values=[""])
df = meta.merge(clin[["TARGET USI", "Protocol", "Year of Diagnosis"]],
                left_on="patient_id", right_on="TARGET USI")

lib, strand = [], []
for fid in df["file_id"]:
    c = pd.read_csv(f"data/counts/{fid}.tsv", sep="\t", comment="#")
    g = c[c["gene_id"].str.startswith("ENSG")]
    lib.append(g["unstranded"].sum() / 1e6)
    first, second = g["stranded_first"].sum(), g["stranded_second"].sum()
    strand.append(first / (first + second))

df["library_millions"] = lib
df["strand_fraction"] = strand

print(df.groupby("group")[["library_millions", "strand_fraction",
                           "Year of Diagnosis"]].describe().T)
print(pd.crosstab(df["Protocol"], df["group"]))
print(pd.crosstab(df["strand_fraction"].round(1), df["group"]))

names = g[["gene_id", "gene_name"]]
res = pd.read_csv("results/deseq2_relapse.csv").rename(
    columns={"Unnamed: 0": "gene_id"})
res = res.merge(names, on="gene_id", how="left")
res.to_csv("results/deseq2_relapse_named.csv", index=False)
print(res[["gene_name", "log2FoldChange", "padj"]].head(10))
