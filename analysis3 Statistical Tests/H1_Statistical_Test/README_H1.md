# H1 – Statistical Hypothesis Test

**H1:** A matching prompt language gives lower divergence from the corresponding national benchmark, holding the country-specific persona fixed.

## Method

We conduct a one-sided paired t-test on question-level mean differences, using the 240 question–country–LLM comparisons in [`deltas_long.csv`](deltas_long.csv).

1. Calculate the paired JSD difference for each comparison:

   $$\Delta_{H1} = JSD_{\mathrm{national benchmark, nonmatching language}} - JSD_{\mathrm{national benchmark, matching language}}$$

   Positive values support H1.

2. Average the 30 country–LLM differences within each survey question, obtaining **8 question-level means**.

3. Test the hypotheses:

   $$H_0: \mu_{\Delta H1} \leq 0 \qquad \text{vs.} \qquad H_1: \mu_{\Delta H1} > 0$$

   Using the test statistic:

   $$t = \frac{\overline{\Delta}}{s_{\Delta}/\sqrt{8}}$$

   with **7 degrees of freedom**.

4. Calculate the one-sided p-value from the t-distribution. Reject $H_0$ if $p < 0.05$.

The full calculation is implemented in [`statistical_test_H1.py`](statistical_test_H1.py), which reads `deltas_long.csv` and prints the test statistics and conclusion.

## Results

| Statistic | Value |
|---|---:|
| Mean ΔJSD | +0.000623 |
| t-statistic | +0.299 |
| Degrees of freedom | 7 |
| One-sided p-value | 0.387 |

**Conclusion:** H1 is not statistically supported. Since $p = 0.387 > 0.05$, we **do not reject** $H_0$.

*Note: The t-test is based on eight question-level mean differences and assumes that these observations are sufficiently independent and approximately normally distributed.*
