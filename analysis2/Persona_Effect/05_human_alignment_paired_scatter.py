from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

CSV = Path('persona_human_alignment.csv')
OUT = Path('Graphs_Persona_Effect')
OUT.mkdir(exist_ok=True)
QUESTIONS = ['Q1', 'Q10d', 'Q17a', 'Q20', 'Q23a', 'Q28a', 'Q34', 'Q36a']
COUNTRIES = ['Germany', 'Austria', 'Switzerland', 'USA', 'Australia', 'Canada']
MODELS = ['Llama-3.1 8B Instruct', 'Llama-3.1 8B Base',
          'openGPT-X Teuken 7B', 'Qwen2.5 7B Instruct', 'EuroLLM 9B Instruct']
df = pd.read_csv(CSV)

"""Compare JSD with and without country persona for each model."""
fig, ax = plt.subplots(figsize=(8, 7))
for model in MODELS:
    data = df[df['model'] == model]
    ax.scatter(data['jsd_no_persona'], data['jsd_with_persona'], alpha=.65, s=28, label=model)
lim = max(df['jsd_no_persona'].max(), df['jsd_with_persona'].max()) * 1.03
ax.plot([0, lim], [0, lim], color='black', linestyle='--', linewidth=1, label='No change')
ax.set_xlim(0, lim)
ax.set_ylim(0, lim)
ax.set_aspect('equal', adjustable='box')
ax.set_xlabel('JSD to Human – Without Persona')
ax.set_ylabel('JSD to Human – With Persona')
ax.set_title('Human Alignment: With vs. Without Country Persona')
ax.legend(fontsize=8, loc='upper left')
ax.grid(alpha=.15)
fig.tight_layout()
fig.savefig(OUT / '05_human_alignment_paired_scatter.png', dpi=250)
plt.show()
plt.close(fig)
