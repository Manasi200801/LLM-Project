from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

CSV = Path('prompt_robustness_with_jsd.csv')
OUT = Path('Graphs_Robustness')
OUT.mkdir(exist_ok=True)

questions = ['Q1', 'Q10d', 'Q17a', 'Q20', 'Q23a', 'Q28a', 'Q34', 'Q36a']
countries = ['Germany', 'Austria', 'Switzerland', 'USA', 'Australia', 'Canada']

df = pd.read_csv(CSV)
# JSD is repeated for each answer category: keep one value per question/country/model.
scores = df.groupby(['item', 'country', 'model'], as_index=False)['jsd'].first()
table = scores.pivot_table(index='item', columns='country', values='jsd', aggfunc='mean')
table = table.reindex(index=questions, columns=countries)

fig, ax = plt.subplots(figsize=(10.5, 6.8))
im = ax.imshow(table, cmap='YlOrRd', aspect='auto', vmin=0, vmax=0.72)
ax.set_xticks(range(len(countries)), countries, rotation=20, ha='right')
ax.set_yticks(range(len(questions)), questions)
for i in range(len(questions)):
    for j in range(len(countries)):
        ax.text(j, i, f'{table.iloc[i, j]:.3f}', ha='center', va='center')
fig.colorbar(im, ax=ax, label='Mean JSD')
ax.set_title('Answer-Order Sensitivity by Country and Question\nAverage Across 5 LLMs')
fig.tight_layout()
fig.savefig(OUT / '02_robustness_heatmap_countries.png', dpi=250)
plt.show()
plt.close(fig)
