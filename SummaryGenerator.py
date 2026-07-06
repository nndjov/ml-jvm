# ==========================================================
# N. Jovanovic 2026
# ==========================================================

import pandas as pd

# ==========================================================
# Configuration
# ==========================================================

INPUT_FILE = "results.csv"
OUTPUT_FILE = "results_summary.csv"

# ==========================================================
# Load
# ==========================================================

df = pd.read_csv(INPUT_FILE)

required_columns = [
    "CompileThreshold",
    "MaxInlineSize",
    "FreqInlineSize",
    "Run",
    "Time"
]

for col in required_columns:
    if col not in df.columns:
        raise ValueError(f"Missing column: {col}")

# ==========================================================
# Summary
# ==========================================================

results = []

group_columns = [
    "CompileThreshold",
    "MaxInlineSize",
    "FreqInlineSize"
]

for keys, group in df.groupby(group_columns):

    ct, mis, fis = keys

    q1 = group["Time"].quantile(0.25)
    q3 = group["Time"].quantile(0.75)
    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    filtered = group[
        (group["Time"] >= lower) &
        (group["Time"] <= upper)
    ]

    results.append({

        "CompileThreshold": ct,

        "MaxInlineSize": mis,

        "FreqInlineSize": fis,

        "MeanTime": filtered["Time"].mean(),

        "MedianTime": filtered["Time"].median(),

        "MinTime": filtered["Time"].min(),

        "MaxTime": filtered["Time"].max(),

        "Std": filtered["Time"].std(ddof=1),

        "CV": filtered["Time"].std(ddof=1) / filtered["Time"].mean(),

        "Runs": len(group),

        "UsedRuns": len(filtered),

        "RemovedOutliers": len(group) - len(filtered)

    })

summary = pd.DataFrame(results)

summary = summary.sort_values([
    "CompileThreshold",
    "MaxInlineSize",
    "FreqInlineSize"
])

summary.to_csv(
    OUTPUT_FILE,
    index=False
)

# ==========================================================
# Report
# ==========================================================

print()
print("=" * 60)
print("SUMMARY")
print("=" * 60)

print(summary)

print()
print("=" * 60)
print(f"Configurations      : {len(summary)}")
print(f"Total measurements  : {len(df)}")
print(f"Removed outliers    : {summary['RemovedOutliers'].sum()}")
print("=" * 60)

print()
print(f"Saved to {OUTPUT_FILE}")
