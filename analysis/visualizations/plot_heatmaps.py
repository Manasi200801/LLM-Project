
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "effect_sizes_out" / "deltas_long_updated_5.12.csv"

OUTPUT_DIR = BASE_DIR / "visualizations" / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

# H1: Model vs Country

h1 = df.pivot_table(
    index="model",
    columns="country",
    values="delta1_h1",
    aggfunc="mean"
)

limit_h1 = h1.abs().max().max()

fig, ax = plt.subplots(figsize=(12, 6))

sns.heatmap(
    h1,
    annot=True,
    fmt=".3f",
    cmap="RdBu",
    center=0,
    vmin=-limit_h1,
    vmax=limit_h1,
    linewidths=0.5,
    cbar_kws={"label": "Mean JSD Difference (Delta 1)"},
    ax=ax
)

ax.set_title("H1: Language-Matching Effect by Model and Country")
ax.set_xlabel("Country")
ax.set_ylabel("LLM Model")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "h1_model_country_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

# H2: Model vs Survey Question

h2 = df.pivot_table(
    index="model",
    columns="item",
    values="delta2_h2",
    aggfunc="mean"
)

h2 = h2.reindex(columns=[
    "Q1", "Q10d", "Q17a", "Q20",
    "Q23a", "Q28a", "Q34", "Q36a"
])

limit_h2 = h2.abs().max().max()

fig, ax = plt.subplots(figsize=(13, 6))

sns.heatmap(
    h2,
    annot=True,
    fmt=".3f",
    cmap="RdBu",
    center=0,
    vmin=-limit_h2,
    vmax=limit_h2,
    linewidths=0.5,
    cbar_kws={"label": "Mean JSD Difference (Delta 2)"},
    ax=ax
)

ax.set_title("H2: Persona Effect by Model and Survey Question")
ax.set_xlabel("Survey Question")
ax.set_ylabel("LLM Model")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "h2_model_question_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
