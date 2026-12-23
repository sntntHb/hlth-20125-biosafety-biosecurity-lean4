# HLTH-20125: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20125: Layered Biosafety Containment, Dual-Use Screening Sensitivity, and Expected Outbreak Loss Thresholds

[![Verify Lean 4](https://github.com/sntntHb/hlth-20125-biosafety-biosecurity-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20125-biosafety-biosecurity-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25486852.svg)](https://doi.org/10.5281/zenodo.25486852)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20125** (Stephen A. Morse, *"Grand challenge in biosafety and biosecurity"*, *Frontiers in Bioengineering and Biotechnology*, 2024/2025, `doi:10.3389/fbioe.2024.1538723`).

## Verification
```bash
lean -o BiosafetyBiosecurityResolution.olean BiosafetyBiosecurityResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25486852`](https://doi.org/10.5281/zenodo.25486852)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25486851`](https://doi.org/10.5281/zenodo.25486851)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
