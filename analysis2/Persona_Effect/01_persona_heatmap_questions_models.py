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

"""Mean persona effect by question and LLM, averaged across six countries."""
from matplotlib.colors import TwoSlopeNorm

table = df.pivot_table(index='question', columns='model', values='delta_jsd').reindex(index=QUESTIONS, columns=MODELS)
fig, ax = plt.subplots(figsize=(11, 6.5))
limit = max(0.03, np.nanmax(np.abs(table.to_numpy())))
im = ax.imshow(table, cmap='RdBu_r', norm=TwoSlopeNorm(vmin=-limit, vcenter=0, vmax=limit), aspect='auto')
ax.set_xticks(range(len(MODELS)), MODELS, rotation=25, ha='right')
ax.set_yticks(range(len(QUESTIONS)), QUESTIONS)
for i in range(len(QUESTIONS)):
    for j in range(len(MODELS)):
        value = table.iloc[i, j]
        label = '0.000' if abs(value) < 0.0005 else f'{value:+.3f}'
        ax.text(j, i, label, ha='center', va='center', fontsize=9,
                color='white' if abs(value) > limit * .62 else '#222222')
fig.colorbar(im, ax=ax, label='Mean ΔJSD (persona − no persona)')
ax.set_title('Persona Effect by Question and LLM\nMean Across 6 Countries')
fig.tight_layout()
fig.savefig(OUT / '01_persona_heatmap_questions_models.png', dpi=250)
plt.show()
plt.close(fig)

plt.show()
