# Persona Effect on Human Alignment – Statistical Test

This analysis tests whether country-specific personas improve the alignment of LLM response distributions with their national human survey benchmarks, keeping the prompt language fixed.

## Method

1. Load the 240 question–country–model comparisons from [`persona_human_alignment.csv`](persona_human_alignment.csv).
2. Use the existing `delta_jsd` column, defined as:

   \[
   \Delta JSD = JSD_{\text{Persona}} - JSD_{\text{No Persona}}
   \]

   **Negative values indicate improved human alignment with a persona.**
3. Average the 30 country–model differences within each of the eight survey questions.
4. Perform a **one-sided one-sample t-test on the eight question-level mean differences** (equivalent to a paired t-test on the aggregated differences):

   \[
   H_0: \mu_{\Delta} \geq 0, \qquad H_1: \mu_{\Delta} < 0
   \]

   \[
   t = \frac{\bar\Delta}{s_{\Delta}/\sqrt{8}}, \qquad df=7
   \]

## Python implementation

The full calculation is implemented in [`statistical_test_PersonaEffect.py`](statistical_test_PersonaEffect.py), which reads `persona_human_alignment.csv` and prints the question-level means, t-statistic, p-value, and conclusion.

## Results

| Statistic | Value |
|---|---:|
| Mean ΔJSD | −0.014460814385382634 |
| t-statistic | -1.0436086843167836 |
| Degrees of freedom | 7 |
| One-sided p-value | 0.1656806876874066 |

**Conclusion:** At α = 0.05, we fail to reject \(H_0\). The average persona effect is in the expected direction but is not statistically significant.


*Note: The t-test is based on eight question-level mean differences and assumes that these observations are sufficiently independent and approximately normally distributed.*
