from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

CSV = Path('prompt_robustness_with_jsd.csv')
OUT = Path('Graphs_Robustness')
OUT.mkdir(exist_ok=True)
COUNTRY, QUESTION = 'USA', 'Q10d'
models = ['Llama-3.1 8B Instruct', 'Llama-3.1 8B Base',
          'openGPT-X Teuken 7B', 'Qwen2.5 7B Instruct', 'EuroLLM 9B Instruct']

df = pd.read_csv(CSV)
df = df[(df['country'] == COUNTRY) & (df['item'] == QUESTION)].copy()
if df.empty:
    raise ValueError(f'No data for {COUNTRY} / {QUESTION}')

fig, axes = plt.subplots(2, 3, figsize=(17, 9.5), sharey=True)
axes = axes.ravel()
series = [('human_probability', 'Human', 'tab:blue', 'o'),
          ('mean_original', 'Original LLM Responses (T1–T3)', 'tab:orange', 'o'),
          ('mean_modified', 'Reversed LLM Responses (T1_rev–T3_rev)', 'tab:green', 'o')]

for i, model in enumerate(models):
    ax = axes[i]
    data = df[df['model'] == model].copy()
    data['order'] = pd.to_numeric(data['answer_category'].str.extract(r'^(\d+)')[0], errors='coerce')
    data = data.sort_values('order', kind='stable')
    x = np.arange(len(data))
    for column, label, color, marker in series:
        ax.plot(x, data[column] * 100, marker=marker, color=color, label=label, linewidth=2)
    labels = data['answer_category'].str.replace(r'^\d+\.\s*', '', regex=True)
    ax.set_xticks(x, labels, rotation=30, ha='right')
    ax.set_title(model, fontweight='bold')
    ax.set_ylim(0, 105)
    ax.grid(axis='y', alpha=.3, linestyle='--')
    if i % 3 == 0:
        ax.set_ylabel('Probability (%)')

axes[-1].set_visible(False)
handles, labels = axes[0].get_legend_handles_labels()
fig.legend(handles, labels, loc='upper center', bbox_to_anchor=(.5, .95), ncol=3, frameon=False)
fig.suptitle(f'Example: {COUNTRY} – {QUESTION}: Human vs. Original LLM Responses vs. Reversed LLM Responses', fontsize=16)
fig.subplots_adjust(top=.85, bottom=.12, hspace=.6, wspace=.25)
fig.savefig(OUT / '03_example_usa_q10d_comparison.png', dpi=250, bbox_inches='tight')
plt.show()
plt.close(fig)
