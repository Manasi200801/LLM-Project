from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

CSV = Path('prompt_robustness_with_jsd.csv')
OUT = Path('Graphs_Robustness')
OUT.mkdir(exist_ok=True)

questions = ['Q1', 'Q10d', 'Q17a', 'Q20', 'Q23a', 'Q28a', 'Q34', 'Q36a']
models = ['Llama-3.1 8B Instruct', 'Llama-3.1 8B Base',
          'openGPT-X Teuken 7B', 'Qwen2.5 7B Instruct', 'EuroLLM 9B Instruct']

df = pd.read_csv(CSV)
# JSD is repeated for each answer category: keep one value per question/country/model.
scores = df.groupby(['item', 'country', 'model'], as_index=False)['jsd'].first()
table = scores.pivot_table(index='item', columns='model', values='jsd', aggfunc='mean')
table = table.reindex(index=questions, columns=models)

fig, ax = plt.subplots(figsize=(11, 6.8))
im = ax.imshow(table, cmap='YlOrRd', aspect='auto', vmin=0, vmax=0.72)
ax.set_xticks(range(len(models)), models, rotation=25, ha='right')
ax.set_yticks(range(len(questions)), questions)
for i in range(len(questions)):
    for j in range(len(models)):
        ax.text(j, i, f'{table.iloc[i, j]:.3f}', ha='center', va='center')
fig.colorbar(im, ax=ax, label='Mean JSD')
ax.set_title('Answer-Order Sensitivity by LLM and Question')
fig.tight_layout()
fig.savefig(OUT / '01_robustness_heatmap_models.png', dpi=250)
plt.show()
plt.close(fig)
