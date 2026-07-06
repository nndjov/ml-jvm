# ==========================================================
# N. Jovanovic 2026, program generise slike
# ==========================================================

import pandas as pd
import matplotlib.pyplot as plt

# ==========================================================
# Input files
# ==========================================================

SUMMARY_FILE = "results_summary_filtered.csv"
MODEL_FILE = "model_results.csv"

# ==========================================================
# Load data
# ==========================================================

summary = pd.read_csv(SUMMARY_FILE)
models = pd.read_csv(MODEL_FILE)

# ==========================================================
# Figure 5.1 - CompileThreshold
# ==========================================================

data = (
    summary
    .groupby("CompileThreshold")["MedianTime"]
    .agg(["mean", "std"])
    .reset_index()
)

plt.figure(figsize=(7, 4))
plt.errorbar(
    data["CompileThreshold"],
    data["mean"],
    yerr=data["std"],
    marker="o",
    capsize=5
)
plt.xlabel("CompileThreshold")
plt.ylabel("Median execution time (ms)")
plt.title("Influence of CompileThreshold on execution time")
plt.grid(True)
plt.tight_layout()
plt.savefig("Figure_5_1_CompileThreshold.png", dpi=300)
plt.close()

# ==========================================================
# Figure 5.2 - MaxInlineSize
# ==========================================================

data = (
    summary
    .groupby("MaxInlineSize")["MedianTime"]
    .agg(["mean", "std"])
    .reset_index()
)

plt.figure(figsize=(7, 4))
plt.errorbar(
    data["MaxInlineSize"],
    data["mean"],
    yerr=data["std"],
    marker="o",
    capsize=5
)
plt.xlabel("MaxInlineSize")
plt.ylabel("Median execution time (ms)")
plt.title("Influence of MaxInlineSize on execution time")
plt.grid(True)
plt.tight_layout()
plt.savefig("Figure_5_2_MaxInlineSize.png", dpi=300)
plt.close()

# ==========================================================
# Figure 5.3 - FreqInlineSize
# ==========================================================

data = (
    summary
    .groupby("FreqInlineSize")["MedianTime"]
    .agg(["mean", "std"])
    .reset_index()
)

plt.figure(figsize=(7, 4))
plt.errorbar(
    data["FreqInlineSize"],
    data["mean"],
    yerr=data["std"],
    marker="o",
    capsize=5
)
plt.xlabel("FreqInlineSize")
plt.ylabel("Median execution time (ms)")
plt.title("Influence of FreqInlineSize on execution time")
plt.grid(True)
plt.tight_layout()
plt.savefig("Figure_5_3_FreqInlineSize.png", dpi=300)
plt.close()

# ==========================================================
# Figure 5.4 - RMSE comparison
# ==========================================================

models_sorted = models.sort_values("RMSE Mean")

plt.figure(figsize=(8, 4))
plt.bar(
    models_sorted["Model"],
    models_sorted["RMSE Mean"],
    yerr=models_sorted["RMSE Std"],
    capsize=5
)
plt.ylabel("RMSE (ms)")
plt.title("RMSE comparison of regression models")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
plt.savefig("Figure_5_4_RMSE_Comparison.png", dpi=300)
plt.close()

# ==========================================================
# Figure 5.5 - R2 comparison
# ==========================================================

models_sorted = models.sort_values("R2 Mean", ascending=False)

plt.figure(figsize=(8, 4))
plt.bar(
    models_sorted["Model"],
    models_sorted["R2 Mean"],
    yerr=models_sorted["R2 Std"],
    capsize=5
)
plt.ylabel("R2")
plt.title("R2 comparison of regression models")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
plt.savefig("Figure_5_5_R2_Comparison.png", dpi=300)
plt.close()

# ==========================================================
# Done
# ==========================================================

print("Figures generated:")
print("Figure_5_1_CompileThreshold.png")
print("Figure_5_2_MaxInlineSize.png")
print("Figure_5_3_FreqInlineSize.png")
print("Figure_5_4_RMSE_Comparison.png")
print("Figure_5_5_R2_Comparison.png")
