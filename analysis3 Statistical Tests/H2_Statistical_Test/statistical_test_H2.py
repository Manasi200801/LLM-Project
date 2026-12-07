from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import ttest_1samp

CSV = Path('deltas_long.csv')
QUESTIONS = ['Q1', 'Q10d', 'Q17a', 'Q20', 'Q23a', 'Q28a', 'Q34', 'Q36a']

df = pd.read_csv(CSV)

# Validate the intended paired study design.
assert not df[['item', 'country', 'model']].duplicated().any(), 'Duplicate pairs detected'
assert df.groupby('item').size().reindex(QUESTIONS).eq(30).all(), 'Expected 30 pairs per question'
assert len(df) == len(QUESTIONS) * 30, 'Unexpected number of observations'
assert df[['lang_jsd_persona', 'lang_jsd_no_persona']].notna().all().all(), 'Missing JSD values'

# Average over the 30 country-model comparisons within each survey question.
item_means = df.groupby('item')['delta2_h2'].mean().reindex(QUESTIONS)

# One-sided t-test on the eight question-level paired differences.
result = ttest_1samp(item_means, popmean=0, alternative='greater')

n = len(item_means)
mean = item_means.mean()
sd = item_means.std(ddof=1)
se = sd / np.sqrt(n)


print('N questions:', n)
print('Mean difference:', mean)
print('Sample SD:', sd)
print('Standard error:', se)
print('t-statistic:', result.statistic)
print('Degrees of freedom:', n - 1)
print('One-sided p-value:', result.pvalue)

if result.pvalue < 0.05:
    print('Conclusion: Reject H0 in favor of H2')
else:
    print('Conclusion: Do not reject H0')
