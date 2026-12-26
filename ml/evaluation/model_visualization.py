
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 1. PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

REPORT_DIR = PROJECT_ROOT / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

comparison_path = REPORT_DIR / "model_comparison.csv"

# ==========================================
# 2. LOAD MODEL COMPARISON DATA
# ==========================================

df = pd.read_csv(comparison_path)

print("\nMODEL COMPARISON DATA")
print(df)

sns.set_theme(style="whitegrid")

# ==========================================
# 3. MAE COMPARISON
# ==========================================

plt.figure(figsize=(9, 5))

sns.barplot(
    data=df,
    x="Model",
    y="MAE"
)

plt.title("MAE Comparison of Models")
plt.xlabel("Machine Learning Models")
plt.ylabel("Mean Absolute Error")

plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig(
    REPORT_DIR / "mae_comparison.png",
    dpi=300
)

plt.show()

# ==========================================
# 4. RMSE COMPARISON
# ==========================================

plt.figure(figsize=(9, 5))

sns.barplot(
    data=df,
    x="Model",
    y="RMSE"
)

plt.title("RMSE Comparison of Models")
plt.xlabel("Machine Learning Models")
plt.ylabel("Root Mean Squared Error")

plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig(
    REPORT_DIR / "rmse_comparison.png",
    dpi=300
)

plt.show()

# ==========================================
# 5. R2 SCORE COMPARISON
# ==========================================

plt.figure(figsize=(9, 5))

sns.barplot(
    data=df,
    x="Model",
    y="R2 Score"
)

plt.title("R2 Score Comparison of Models")
plt.xlabel("Machine Learning Models")
plt.ylabel("R2 Score")

plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig(
    REPORT_DIR / "r2_comparison.png",
    dpi=300
)

plt.show()

# ==========================================
# 6. ALL METRICS COMPARISON
# ==========================================

metrics = ["MAE", "RMSE", "R2 Score"]

fig, axes = plt.subplots(
    1, 3,
    figsize=(16, 5)
)

for ax, metric in zip(axes, metrics):

    sns.barplot(
        data=df,
        x="Model",
        y=metric,
        ax=ax
    )

    ax.set_title(f"{metric} Comparison")
    ax.tick_params(axis="x", rotation=25)

plt.tight_layout()

plt.savefig(
    REPORT_DIR / "all_metrics_comparison.png",
    dpi=300
)

plt.show()

print("\nMODEL VISUALIZATION COMPLETED")
print("Charts saved inside reports folder.")
