# H2 – Statistical Hypothesis Test

**H2:** Country-specific personas reduce the divergence between German and English LLM response distributions.

## Method

We conduct a **one-sided paired t-test** on question-level mean differences, using the 240 question–country–LLM comparisons in [`deltas_long.csv`](deltas_long.csv).

1. Calculate the JSD difference for each matched comparison:

   $$\Delta_{H2} = JSD_{\text{No Persona EN prompt, No Persona DE prompt}} - JSD_{\text{Persona EN prompt, Persona DE prompt}}$$

   Positive values support H2.

2. Average the 30 country–LLM differences per question, giving **8 question-level means**.
3. Test the hypotheses:

$$H_0: \mu_{\Delta H2} \leq 0 \qquad \text{vs.} \qquad H_1: \mu_{\Delta H2} > 0$$

Using the test statistic:  
   $$t = \frac{\overline{\Delta}}{s_{\Delta}/\sqrt{8}}$$

   with **7 degrees of freedom**.
4. Calculate the one-sided p-value from the t-distribution; reject $H_0$ if $p < 0.05$.

The full calculation is implemented in [`statistical_test_H2.py`](statistical_test_H2.py), which reads `deltas_long.csv` and prints the question-level means, t-statistic, p-value, and conclusion.

## Results

| Statistic | Value |
|---|---:|
| Mean ΔJSD | −0.002707 |
| t-statistic | −0.373 |
| Degrees of freedom | 7 |
| One-sided p-value | 0.640 |

**Conclusion:** H2 is not statistically supported. Since $p = 0.640 > 0.05$, we **do not reject $H_0$**.

*Note: The t-test is based on eight question-level mean differences and assumes that these observations are sufficiently independent and approximately normally distributed.*
