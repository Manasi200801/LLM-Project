# Answer-Order Robustness Analysis

This repository contains Python scripts to analyze how reversing or rotating survey answer options affects LLM-generated response distributions.

The analysis covers eight survey questions, six countries, and five language models.

## Visualizations

### 01 – JSD Heatmap by Question and LLM

**File:** `01_jsd_heatmap_models.py`

Visualizes the average Jensen–Shannon Divergence (JSD) between original and modified response distributions for each survey question and LLM, averaged across six countries.

### 02 – JSD Heatmap by Question and Country

**File:** `02_jsd_heatmap_countries.py`

Compares answer-order sensitivity across eight survey questions and six countries, averaged across five LLMs.

### 03 – USA Q10d Lineplots

**File:** `03_usa_q10d_lineplots.py`

Displays five line plots for survey question Q10d in the USA, one for each LLM. Each plot compares three response distributions:

- Human survey probabilities
- Mean original probabilities (T1–T3)
- Mean reversed probabilities (T1_rev–T3_rev)

This visualization highlights how reversing answer options affects individual response categories compared to the human survey benchmark.

## Data

All scripts use `prompt_robustness_with_jsd.csv`, containing the original, modified, and human response probabilities.

## Requirements

Install the required Python libraries:

```bash
pip install pandas numpy scipy matplotlib
```

Each script can be executed independently to generate its corresponding visualization.
