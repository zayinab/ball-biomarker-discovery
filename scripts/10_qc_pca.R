library(DESeq2)

counts <- read.csv("data/count_matrix.csv", row.names = 1, check.names = FALSE)
meta <- read.csv("results/metadata_final.csv", row.names = "patient_id")
meta <- meta[colnames(counts), ]
meta$group <- factor(meta$group, levels = c("NoRelapse", "Relapse"))

# sequencing depth per patient
lib <- colSums(counts) / 1e6
print(summary(lib))

# remove very low-count genes
keep <- rowSums(counts >= 10) >= 20
counts <- counts[keep, ]
cat("Genes kept:", nrow(counts), "\n")

dds <- DESeqDataSetFromMatrix(counts, meta, design = ~ group)
vsd <- vst(dds, blind = TRUE)

p <- plotPCA(vsd, intgroup = "group")
ggplot2::ggsave("figures/pca_group.png", p, width = 7, height = 5)
saveRDS(vsd, "data/vsd.rds")
