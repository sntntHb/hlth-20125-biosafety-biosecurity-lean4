# HLTH-20125: Pure Lean 4 Formal Resolution of HLTH-20125: Layered Biosafety Containment, Dual-Use Screening Sensitivity, and Expected Outbreak Loss Thresholds

[![Verify Lean 4](https://github.com/sntntHb/hlth-20125-biosafety-biosecurity-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20125-biosafety-biosecurity-lean4/actions/workflows/verify-lean4.yml)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20125** (Stephen A. Morse, *"Grand challenge in biosafety and biosecurity"*, *Frontiers in Bioengineering and Biotechnology*, 2024/2025, `doi:10.3389/fbioe.2024.1538723`).

## Verification
```bash
lean -o BiosafetyBiosecurityResolution.olean BiosafetyBiosecurityResolution.lean
python3 verify_all.py
```
