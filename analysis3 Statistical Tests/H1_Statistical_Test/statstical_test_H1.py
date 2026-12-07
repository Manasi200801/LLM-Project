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

# Avoid treating 30 related country-model observations as independent
# observations within each question.
item_means = df.groupby('item')['delta1_h1'].mean().reindex(QUESTIONS)

# Paired t-test on the eight question means (equivalently, one-sample t-test
# against zero on their paired differences).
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
    print('Conclusion: Reject H0 in favor of H1')
else:
    print('Conclusion: Do not reject H0')
