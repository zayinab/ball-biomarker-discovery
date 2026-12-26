library(DESeq2)

counts <- read.csv("data/count_matrix.csv", row.names = 1, check.names = FALSE)
meta <- read.csv("results/metadata_final.csv", row.names = "patient_id")
meta <- meta[colnames(counts), ]
clin <- read.csv("results/ball_clinical.csv", check.names = FALSE)

s <- clin[["ALL Molecular Subtype"]][match(rownames(meta), clin[["TARGET USI"]])]
meta$subtype <- "Other"
meta$subtype[grepl("ETV6", s)] <- "ETV6_RUNX1"
meta$subtype[grepl("TCF3-PBX1", s)] <- "TCF3_PBX1"
meta$subtype[grepl("Hyperdiploid|Trisomy", s)] <- "Hyperdiploid"
meta$subtype <- factor(meta$subtype)
meta$group <- factor(meta$group, levels = c("NoRelapse", "Relapse"))
print(table(meta$subtype, meta$group))

prot <- clin[["Protocol"]][match(rownames(meta), clin[["TARGET USI"]])]
keep <- prot == "AALL0232"
meta <- droplevels(meta[keep, ])
counts <- counts[, rownames(meta)]
print(table(meta$subtype, meta$group))
counts <- counts[rowSums(counts >= 10) >= 20, ]
dds <- DESeqDataSetFromMatrix(counts, meta, design = ~ subtype + group)
dds <- DESeq(dds)
res <- results(dds, contrast = c("group", "Relapse", "NoRelapse"))
summary(res, alpha = 0.05)

res <- as.data.frame(res[order(res$padj), ])
write.csv(res, "results/deseq2_AALL0232.csv")
print(head(res, 10))
