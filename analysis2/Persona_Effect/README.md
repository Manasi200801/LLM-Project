# Persona Effect – Human Alignment Analysis

This folder contains Python scripts analyzing whether country-specific personas improve the alignment between LLM-generated responses and human survey distributions.

The analysis covers **8 survey questions, 6 countries, and 5 LLMs**, using Jensen–Shannon Divergence (JSD).

The persona effect is calculated as:

**ΔJSD = JSD with Persona − JSD without Persona**

For the **JSD with Persona** we calculate the JSD of the **Human Survey** and the **LLM responses with a country-specific person**

For the **JSD without Persona** we calculate the JSD of the **Human Survey** and the **LLM responses without a country-specific person**

Negative values indicate improved human alignment, while positive values indicate reduced alignment.

## Visualizations

1. **`01_persona_heatmap_questions_models.py`**  
   Heatmap showing the average persona effect by survey question and LLM across six countries. Blue represents improvement, while red shows deterioration.

2. **`02_persona_heatmap_countries_models.py`**  
   Heatmap comparing persona effects across countries and LLMs, averaged over eight survey questions.

3. **`03_persona_effect_boxplots_questions.py`**  
   Displays the distribution and variability of persona effects across survey questions.

4. **`04_improvement_share_by_question.py`**  
   Shows the percentage of model-country combinations with improved human alignment for each survey question.

5. **`05_human_alignment_paired_scatter.py`**  
   Compares JSD values with and without personas to visualize improvements and deteriorations in human alignment.


## Data

All scripts use `persona_human_alignment.csv`, containing 240 comparisons derived from the survey analysis.

## Requirements

```bash
pip install pandas numpy matplotlib
```

Each script runs independently and saves its visualization in the `Graphs_Persona_Effect` folder.
