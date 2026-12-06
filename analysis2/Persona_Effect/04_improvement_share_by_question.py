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

"""Percentage of improved comparisons by survey question."""
share = (df.assign(improved=df['delta_jsd'] < 0)
           .groupby('question')['improved'].mean().reindex(QUESTIONS) * 100)
fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.bar(QUESTIONS, share, color='#2e8072')
for bar, val in zip(bars, share):
    ax.text(bar.get_x() + bar.get_width()/2, val + 1, f'{val:.1f}%', ha='center', fontsize=9)
ax.set_ylim(0, 100)
ax.set_ylabel('Improved comparisons (%)')
ax.set_title('Persona Improvement Rate by Question')
ax.axhline(50, linestyle='--', color='#777777', linewidth=1)
ax.grid(axis='y', alpha=.2)
ax.set_axisbelow(True)
fig.tight_layout()
fig.savefig(OUT / '04_improvement_share_by_question.png', dpi=250)
plt.show()
plt.close(fig)
