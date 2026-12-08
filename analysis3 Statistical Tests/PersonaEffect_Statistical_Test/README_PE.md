# Persona Effect on Human Alignment – Statistical Test

This analysis tests whether country-specific personas improve the alignment of LLM response distributions with national human survey benchmarks, keeping the prompt language fixed.

## Method

We conduct a **one-sided paired t-test on question-level mean differences**, using the 240 question–country–model comparisons in [`persona_human_alignment.csv`](persona_human_alignment.csv).

1. Use the existing `delta_jsd` column, defined as:

   $$\Delta JSD_{\mathrm{PE}} = JSD_{\mathrm{National Benchmark, Persona}} - JSD_{\mathrm{National Benchmark, No\ Persona}}$$

   **Negative values** indicate improved human alignment with a country-specific persona.

2. Average the 30 country–model differences within each survey question, obtaining **8 question-level means**.

3. Test the hypotheses:

  $$H_0: \mu_{\Delta JSD_{PE}} \geq 0
\qquad \text{vs.} \qquad
H_1: \mu_{\Delta JSD_{PE}} < 0$$

   Using the test statistic:

   $$t = \frac{\overline{\Delta}}{s_{\Delta}/\sqrt{8}}$$

   with **7 degrees of freedom**.

4. Calculate the one-sided p-value from the t-distribution; reject $H_0$ if $p < 0.05$.

## Python Implementation

The full calculation is implemented in [`statistical_test_PersonaEffect.py`](statistical_test_PersonaEffect.py), which reads `persona_human_alignment.csv` and prints the question-level means, t-statistic, p-value, and conclusion.

## Results

| Statistic | Value |
|---|---:|
| Mean ΔJSD | −0.014461 |
| t-statistic | −1.044 |
| Degrees of freedom | 7 |
| One-sided p-value | 0.166 |

**Conclusion:** At $\alpha = 0.05$, we **do not reject $H_0$**. The average persona effect is in the expected direction but is not statistically significant.

*Note: The t-test is based on eight question-level mean differences and assumes that these observations are sufficiently independent and approximately normally distributed.*
