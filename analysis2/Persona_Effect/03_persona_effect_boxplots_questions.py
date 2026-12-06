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

"""Distribution of persona effects by survey question."""
values = [df.loc[df['question'] == q, 'delta_jsd'].to_numpy() for q in QUESTIONS]
fig, ax = plt.subplots(figsize=(11, 6))
ax.boxplot(values, tick_labels=QUESTIONS, medianprops=dict(color='#be5a50', linewidth=2))
for i, v in enumerate(values, 1):
    ax.scatter(np.random.default_rng(i).normal(i, .055, len(v)), v, s=12, color='#6b7280', alpha=.35)
ax.axhline(0, color='black', linewidth=1)
ax.set_ylabel('ΔJSD (persona − no persona)')
ax.set_title('Variation in Persona Effects by Survey Question')
ax.grid(axis='y', alpha=.2)
fig.tight_layout()
fig.savefig(OUT / '03_persona_effect_boxplots_questions.png', dpi=250)
plt.show()
plt.close(fig)
