
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "effect_sizes_out" / "deltas_long_updated_5.12.csv"

OUTPUT_DIR = BASE_DIR / "visualizations" / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

fig, ax = plt.subplots(figsize=(10, 6))

box = ax.boxplot(
    [
        df["delta1_h1"].dropna(),
        df["delta2_h2"].dropna()
    ],
    patch_artist=True,
    widths=0.4,
    showmeans=True
)

colors = ["#2563EB", "#F59E0B"]

for patch, color in zip(box["boxes"], colors):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)

ax.set_xticks([1, 2])
ax.set_xticklabels([
    "H1: Language Matching",
    "H2: Persona Effect"
])

ax.axhline(0, color="black", linestyle="--")

ax.set_title("Distribution of H1 and H2 Effect Sizes")
ax.set_ylabel("JSD Difference")
ax.grid(axis="y", alpha=0.2)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "h1_h2_distributions.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
