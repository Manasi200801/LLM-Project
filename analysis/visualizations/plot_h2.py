
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "effect_sizes_out" / "h2_by_item.csv"

OUTPUT_DIR = BASE_DIR / "visualizations" / "figures"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

colors = [
    "#16A34A" if value > 0 else "#DC2626"
    for value in df["mean"]
]

fig, ax = plt.subplots(figsize=(11, 6))

ax.barh(df["item"], df["mean"], color=colors)

ax.axvline(0, color="black", linewidth=1)

ax.set_title("H2: Persona Effect on Language Differences")
ax.set_xlabel("Mean JSD Difference (Delta 2)")
ax.set_ylabel("Survey Question")

ax.grid(axis="x", alpha=0.2)
ax.invert_yaxis()

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "h2_persona_effect.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
