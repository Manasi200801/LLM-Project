
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "effect_sizes_out" / "deltas_long_updated_5.12.csv"

OUTPUT_DIR = BASE_DIR / "visualizations" / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

pivot = df.pivot_table(
    index="model",
    columns="country_language",
    values="delta1_h1",
    aggfunc="mean"
)

pivot = pivot[["DE", "EN"]]

ax = pivot.plot(
    kind="barh",
    figsize=(11, 6),
    width=0.7,
    color=["#2563EB", "#F59E0B"]
)

ax.axvline(0, color="black", linewidth=1)

ax.set_title("H1: Language-Matching Effect by Model")
ax.set_xlabel("Mean JSD Difference (Delta 1)")
ax.set_ylabel("LLM Model")

ax.legend(
    handles=ax.containers[:2],
    labels=["German-speaking", "English-speaking"],
    title="Country language"
)

ax.grid(axis="x", alpha=0.2)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "h1_language_matching.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
