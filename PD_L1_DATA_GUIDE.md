# PD-L1 Data Integration Guide

## Purpose

This guide explains how to integrate PD-L1 clinical
information into the HNSCC oral microbiome dataset.

## PD-L1 Status

Accepted categories:

- Positive
- Negative
- Unknown

## Data Integration

Each PD-L1 result must be matched with the correct
microbiome sample identifier.

Example:

| Sample | PD_L1_Status |
|---|---|
| S1 | Positive |
| S2 | Negative |
| S3 | Unknown |

These are illustrative examples, not actual patient results.

## Additional Clinical Variables

Where available, consider collecting:

- PD-L1 Combined Positive Score (CPS)
- PD-L1 Tumor Proportion Score (TPS)
- Age
- Smoking status
- Tumor stage
- HPV status

Keep original CPS and TPS measurements separately.
Do not assume a universal cutoff for classifying samples.

## Data Quality

1. Verify sample identifiers.
2. Check missing clinical information.
3. Avoid assigning unverified PD-L1 labels.
4. Preserve original clinical measurements.
5. Document the assay and scoring criteria.

## Future Analysis

The integrated dataset can support:

- Microbial abundance comparison.
- PD-L1 group-wise analysis.
- Statistical association testing.
- Multivariable logistic regression.

Actual clinical data and appropriate sample sizes
are required for meaningful conclusions.
