# H1 and H2 Visualizations

## Objective

This directory contains graphical representations of the Jensen-Shannon Divergence (JSD) effect-size analysis for hypotheses H1 and H2.

## Data Source

The visualizations use the existing analysis results stored in `analysis/effect_sizes_out/`.

No original experimental data or effect-size calculations have been modified.

## Visualizations

| Figure | Description |
|---|---|
| h1_language_matching.png | Language-matching effects by model and country-language group |
| h2_persona_effect.png | Persona effects across survey questions |
| h1_h2_distributions.png | Distribution and variability of H1 and H2 effect sizes |
| h1_model_country_heatmap.png | H1 effects across models and countries |
| h2_model_question_heatmap.png | H2 effects across models and survey questions |

## Preliminary Findings

### H1: Language Matching

The overall mean effect size is +0.0006. Language matching does not consistently improve alignment with human survey distributions. However, individual models demonstrate different language preferences.

### H2: Persona Effect

The overall mean effect size is -0.0027. Country personas do not consistently reduce language-dependent differences. Their effects vary across models and survey questions.

## Reproducing the Figures

Required Python libraries:

- pandas
- matplotlib
- seaborn

Run the following scripts from the repository root:

- `python analysis/visualizations/plot_h1.py`
- `python analysis/visualizations/plot_h2.py`
- `python analysis/visualizations/plot_distributions.py`
- `python analysis/visualizations/plot_heatmaps.py`

All figures are saved in the `figures/` directory at 300 DPI.

## Limitations

The results are descriptive and preliminary. Positive and negative effect sizes indicate the direction of the observed effects, not statistical significance. Individual comparisons are not necessarily independent.

The figures should be regenerated after the remaining experimental runs are incorporated.


### Updated H1 Results

- Total comparisons: 240
- Positive effects: 115
- Non-positive effects: 125
- Mean effect size: 0.000623
- Median effect size: -0.001594

The overall interpretation remains unchanged. Language matching does not consistently improve alignment with human survey distributions.

The original dataset has been retained for reproducibility.