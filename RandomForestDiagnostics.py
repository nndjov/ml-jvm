# ==========================================================
# N. Jovanovic 2026
# ==========================================================

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import cross_val_predict, KFold
from sklearn.ensemble import RandomForestRegressor

# ==========================================================
# Load data
# ==========================================================

df = pd.read_csv("results_summary_filtered.csv")

X = df[
    [
        "CompileThreshold",
        "MaxInlineSize",
        "FreqInlineSize"
    ]
]

y = df["MedianTime"]

# ==========================================================
# Cross-validation
# ==========================================================

cv = KFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

# ==========================================================
# Model
# ==========================================================

model = RandomForestRegressor(
    n_estimators=300,
    random_state=42
)

# ==========================================================
# Cross-validated predictions
# ==========================================================

y_pred = cross_val_predict(
    model,
    X,
    y,
    cv=cv,
    n_jobs=-1
)

residuals = y - y_pred

# ==========================================================
# Figure 5.6 - Predicted vs Actual
# ==========================================================

plt.figure(figsize=(6, 6))

plt.scatter(y, y_pred)

min_value = min(y.min(), y_pred.min())
max_value = max(y.max(), y_pred.max())

plt.plot(
    [min_value, max_value],
    [min_value, max_value],
    linestyle="--"
)

plt.xlabel("Actual execution time (ms)")
plt.ylabel("Predicted execution time (ms)")
plt.title("Predicted vs. actual execution time (Random Forest)")
plt.grid(True)
plt.tight_layout()

plt.savefig(
    "Figure_5_6_Predicted_vs_Actual_RF.png",
    dpi=300
)

plt.close()

# ==========================================================
# Figure 5.7 - Residual Plot
# ==========================================================

plt.figure(figsize=(7, 4))

plt.scatter(y_pred, residuals)

plt.axhline(
    y=0,
    linestyle="--"
)

plt.xlabel("Predicted execution time (ms)")
plt.ylabel("Residuals (ms)")
plt.title("Residual plot (Random Forest)")
plt.grid(True)
plt.tight_layout()

plt.savefig(
    "Figure_5_7_Residual_Plot_RF.png",
    dpi=300
)

plt.close()

# ==========================================================
# Save diagnostics
# ==========================================================

diagnostics = pd.DataFrame({
    "Actual": y,
    "Predicted": y_pred,
    "Residual": residuals
})

diagnostics.to_csv(
    "random_forest_diagnostics.csv",
    index=False
)

print("Generated:")
print("Figure_5_6_Predicted_vs_Actual_RF.png")
print("Figure_5_7_Residual_Plot_RF.png")
print("random_forest_diagnostics.csv")
