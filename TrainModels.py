# ==========================================================
# N. Jovanovic 2026
# ==========================================================
import pandas as pd

from sklearn.model_selection import RepeatedKFold, cross_validate

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.neural_network import MLPRegressor

# ==========================================================
# Load data
# ==========================================================

df = pd.read_csv("results_summary_filtered.csv")

# ==========================================================
# Features / Target
# ==========================================================

X = df[
    [
        "CompileThreshold",
        "MaxInlineSize",
        "FreqInlineSize"
    ]
]

y = df["MedianTime"]

# ==========================================================
# Cross Validation
# ==========================================================

cv = RepeatedKFold(
    n_splits=5,
    n_repeats=20,
    random_state=42
)

# ==========================================================
# Models
# ==========================================================

models = {

    "Linear Regression":
        LinearRegression(),

    "Polynomial Regression":
        Pipeline([
            ("poly", PolynomialFeatures(degree=2, include_bias=False)),
            ("scaler", StandardScaler()),
            ("model", LinearRegression())
        ]),

    "Random Forest":
        RandomForestRegressor(
            n_estimators=300,
            random_state=42
        ),

    "Gradient Boosting":
        GradientBoostingRegressor(
            random_state=42
        ),

    "MLP":
        Pipeline([
            ("scaler", StandardScaler()),
            ("model",
                MLPRegressor(
                    hidden_layer_sizes=(64, 32),
                    max_iter=5000,
                    random_state=42
                )
            )
        ])
}

# ==========================================================
# Metrics
# ==========================================================

scoring = {
    "MAE": "neg_mean_absolute_error",
    "RMSE": "neg_root_mean_squared_error",
    "R2": "r2"
}

# ==========================================================
# Evaluation
# ==========================================================

results = []

for name, model in models.items():

    scores = cross_validate(
        model,
        X,
        y,
        cv=cv,
        scoring=scoring,
        n_jobs=-1
    )

    results.append({

        "Model": name,

        "MAE Mean": -scores["test_MAE"].mean(),
        "MAE Std": scores["test_MAE"].std(),

        "RMSE Mean": -scores["test_RMSE"].mean(),
        "RMSE Std": scores["test_RMSE"].std(),

        "R2 Mean": scores["test_R2"].mean(),
        "R2 Std": scores["test_R2"].std()

    })

# ==========================================================
# Results
# ==========================================================

results = pd.DataFrame(results)

results = results.sort_values("RMSE Mean")

print()
print(results)

results.to_csv(
    "model_results.csv",
    index=False
)

print()
print("Snimljeno u  model_results.csv")
