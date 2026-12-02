# HNSCC Oral Microbiome Data Cleaning Project

## Project Overview

This project focuses on cleaning and preprocessing oral microbiome
data associated with Head and Neck Squamous Cell Carcinoma (HNSCC).

The project incorporates PD-L1 status to explore potential
associations between oral microbial abundance and tumor
immune checkpoint characteristics.

## Objectives

1. Clean and preprocess microbiome datasets.
2. Handle missing values.
3. Standardize bacterial names and sample identifiers.
4. Integrate PD-L1 clinical status.
5. Compare bacterial abundance across PD-L1 groups.
6. Prepare datasets for downstream statistical analysis.

## Dataset Variables

| Variable | Description |
|---|---|
| Sample | Sample identifier |
| Bacteria | Bacterial species or genus |
| Count | Microbial count |
| PD_L1_Status | Positive, Negative, or Unknown |

## Methodology

- Data cleaning using Python and Pandas.
- Missing-value assessment.
- Data standardization.
- PD-L1 clinical metadata integration.
- Microbial abundance visualization.
- Group-wise abundance comparison.

## Research Significance

This workflow provides a foundation for investigating
relationships between oral microbial composition and
PD-L1 status in HNSCC.

It may help generate hypotheses about microbiome-related
patterns associated with tumor immune characteristics.

## Technologies

- Python
- Pandas
- Matplotlib
- Jupyter Notebook
- GitHub

## Important Data Limitation

The currently included dataset is illustrative and does
not contain verified patient-level PD-L1 results.

Actual clinical metadata is required before biological
comparisons or statistical conclusions can be made.

## Author

Ambritha
