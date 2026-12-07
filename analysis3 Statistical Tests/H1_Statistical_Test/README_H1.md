# H1 – Statistical Hypothesis Test

**H1:** A matching prompt language gives lower divergence from the corresponding national benchmark, holding the country-specific persona fixed.

## Method

We conduct a **one-sided paired t-test on question-level mean differences**, using the 240 question–country–LLM comparisons in [`deltas_long.csv`](deltas_long.csv).

1. We use the calculated JSD difference for each matched comparison from the document:
   \(\delta1_h1 = JSD_{non\text{-}matching} - JSD_{matching} -\). Positive values support H1.
2. Average the 30 country–LLM differences per question, giving **8 question-level means**.
3. Test \(H_0: \mu_{\delta1_h1} \leq 0\) against \(H_1: \mu_{\delta1_h1} > 0\) using \(t = \bar{\Delta}/(s_{\Delta}/\sqrt{8})\), with **7 degrees of freedom**.
4. Calculate the one-sided p-value from the t-distribution; reject H₀ if **p < 0.05**.

The full calculation is implemented in [`statistical_test_H1.py`](statistical_test_H1.py), which reads `deltas_long.csv` and prints the question-level means, t-statistic, p-value, and conclusion.

## Results

| Statistic | Value |
|---|---:|
| Mean ΔJSD | 0.0006232671324600737|
| t-statistic | 0.2985207487606406 |
| Degrees of freedom | 7 |
| One-sided p-value | 0.3869862887864864 |

**Conclusion:** H1 is not statistically supported, as our One-sided p-value is 0.387 which is larger than our α = 0.05, so we fail to reject \(H_0\).

*Note: The t-test is based on eight question-level mean differences and assumes that these observations are sufficiently independent and approximately normally distributed.*
