import pandas as pd

# ==========================================================
# Configuration
# ==========================================================

INPUT_FILE = "results_summary.csv"
OUTPUT_FILE = "results_summary_filtered.csv"

CV_THRESHOLD = 0.05

# ==========================================================
# Load
# ==========================================================

df = pd.read_csv(INPUT_FILE)

# ==========================================================
# Filter
# ==========================================================

filtered = df[df["CV"] <= CV_THRESHOLD].copy()

filtered = filtered.sort_values(
    [
        "CompileThreshold",
        "MaxInlineSize",
        "FreqInlineSize"
    ]
)

# ==========================================================
# Save
# ==========================================================

filtered.to_csv(
    OUTPUT_FILE,
    index=False
)

# ==========================================================
# Report
# ==========================================================

print("=" * 60)
print("FILTER SUMMARY")
print("=" * 60)

print(f"Input configurations : {len(df)}")
print(f"Remaining            : {len(filtered)}")
print(f"Removed              : {len(df) - len(filtered)}")

print()

print(filtered)

print()

print(f"Saved to {OUTPUT_FILE}")
