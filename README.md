# GEN24 synthetic experiment results — archive candidate v1.0.0

# GEN24 — Synthetic Experiment Results and Reproducibility Materials

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25191563.svg)](https://doi.org/10.5281/zenodo.25191563)

## Overview

This repository accompanies the GEN24 multi-layer validation framework for reliable multi-trait genetic evaluation.

It provides scenario-level synthetic experiment results, verification code, provenance information, and file integrity checks to support transparent and independent scientific reanalysis.

## Permanent Archive

- Version: 1.0.0
- Publication date: December 14, 2026
- Publisher: Zenodo
- DOI: https://doi.org/10.5281/zenodo.25191563
- Access: Open Access

## Experimental Design

The archive contains 7,260 experimental scenarios across five complementary experiments.

| Experiment | Scenarios |
|---|---:|
| Fixed-covariance validation | 800 |
| REML-based validation | 80 |
| Manual fault injection | 1,140 |
| Automated mutation testing | 1,220 |
| Graded fault perturbation | 4,020 |
| **Total** | **7,260** |

## Repository Contents

| File | Description |
|---|---|
| experiment1.csv | Fixed-covariance validation results |
| experiment2.csv | REML-based validation results |
| manual.csv | Manual fault injection results |
| automatic.csv | Automated mutation testing results |
| graded.csv | Graded fault perturbation results |
| provenance.csv | Data provenance information |
| verify.py | Results verification script |
| SHA256SUMS.txt | SHA-256 integrity checks for the original archive |
| .zenodo.json | Archive metadata |
| README.md | Repository documentation |

## Reproducibility

The verification script uses the Python standard library and requires no additional third-party packages.

Run the following command from the repository directory:

```bash
python verify.py
```

The script reproduces reported fault detection counts and threshold sensitivity results from the archived scenario-level data.

No model refitting is performed.

## Scope and Limitations

This repository supports results-level reproducibility rather than complete regeneration of the original simulations.

The archive does not include empirical animal records, proprietary GEN24 algorithms, serialized computational engines, private execution logs, or mutation source edits.

The reported validation results should be interpreted within the evaluated experimental conditions and fault library.

## Citation

Lacin, E. (2026). GEN24: Synthetic Experiment Results and Reproducibility Materials for Multi-Layer Validation of Multi-Trait Genetic Evaluation (Version 1.0.0) [Dataset]. Zenodo.

https://doi.org/10.5281/zenodo.25191563

## License

The published Zenodo archive is available under the Creative Commons Attribution 4.0 International (CC BY 4.0) license.

https://creativecommons.org/licenses/by/4.0/

Copyright © 2026 The Authors.

## Author

Ekrem Lacin

Atatürk University, Türkiye

