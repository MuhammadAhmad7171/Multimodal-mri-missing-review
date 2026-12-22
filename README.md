# Multimodal MRI Fusion and Attention With Missing Sequences: A Review

[](#citation)
[](#repository-contents)
[](#reproducing-the-audit-and-figures)
[](#citation)

Supplementary Material S1, extracted summary tables, reproduction scripts, and publication figures for the manuscript:

> **Multimodal MRI Fusion and Attention With Missing Sequences: A Review**  
> Ahmad Muhammad  
> University of Electronic Science and Technology of China (UESTC), Chengdu, China  
> Contact: `ahmadjameel7171@gmail.com`  
> Target journal: *IEEE Transactions on Artificial Intelligence* (under preparation / review)

---

## Key Finding

In brain tumor segmentation with missing MRI sequences, whole-tumor (WT) Dice can remain nearly unchanged while enhancing-tumor (ET) Dice drops sharply. Across an illustrative six-study audit (`RFNet`, `mmFormer`, `M3AE`, `MMCFormer`, `M2FTrans`, and `Missing as Masking`):

- **Withholding `T1c`** reduced **ET** Dice by **25.18 to 30.82 percentage points**, **TC** by **9.05 to 19.6 pp**, and **WT** by **0.20 to 1.89 pp** (`ET > TC > WT` in 6/6 studies).
- **Withholding `FLAIR`** produced the opposite ordering (`WT > ET` in 6/6 studies), reducing **WT** Dice by **1.73 to 6.93 pp**.

No individual patient records, trained model weights, or independent model replications are included. All values are extracted from published summary tables and clinical reports.

---

## Repository Contents

```text
mri-missing-sequences-audit/
├── README.md                    # Complete project overview and reproduction guide
├── evidence/
│   ├── Methods.md               # Extraction protocol, table rules, and data dictionary
│   ├── Selection.pdf            # Evidence inventory diagram (103 retained records)
│   ├── searches.csv             # 46 logged web queries (21 December 2026 update)
│   ├── sources.csv              # 103-record background inventory and role tags
│   ├── citations.csv            # Mapping of citation keys to 93 manuscript references
│   ├── sequence_scores.csv      # 54 extracted regional Dice means (ET, TC, WT)
│   ├── dice.csv                 # 15-subset mmFormer Dice extraction (BraTS 2018)
│   ├── clinical_cases.csv       # Summary estimates for PRIME and I-SPY 2
│   ├── contrasts.py             # Computes 36 Dice differences & verifies mmFormer overlap
│   ├── rows.tex                 # Generated LaTeX rows for Table IV
│   └── plot.py                  # Rebuilds Fig. 7 (loss.pdf) from sequence_scores.csv
└── figures/                     # Optional: place the IEEE figure pack PDFs/PNGs here
    ├── fig1_ieee_architecture.pdf
    ├── fig2_mri_contrasts_and_targets.pdf
    ├── fig3_fusion_taxonomy.pdf
    ├── fig4_masked_cross_attention.pdf
    ├── fig5_controlled_perturbations.pdf
    ├── fig6_mmformer_15_subsets.pdf
    └── fig7_six_study_loss_comparison.pdf
```

---

## Reproducing the Audit and Figures

### Requirements

- **Python 3.x**
- `contrasts.py` uses the Python standard library only.
- `plot.py` requires `numpy` and `matplotlib`.

```bash
pip install numpy matplotlib
```

### Run the Scripts

Run from the repository root:

```bash
# 1. Recompute Table IV Dice differences (writes evidence/rows.tex)
#    and cross-check mmFormer's three shared rows against evidence/dice.csv
python evidence/contrasts.py

# 2. Rebuild Fig. 7 (writes loss.pdf in the repository root)
python evidence/plot.py
```

---

## Summary of Extracted Benchmark Scores

Full-input Dice (%) and single-sequence omission losses (percentage points, `full − omitted`) from `evidence/sequence_scores.csv`:

| Method | BraTS | Full ET | Full TC | Full WT | −T1c ET | −T1c TC | −T1c WT | −FLAIR ET | −FLAIR TC | −FLAIR WT |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| RFNet | 2020 | 78.00 | 85.21 | 91.11 | 28.08 | 10.02 | 0.51 | 1.01 | 1.74 | 2.86 |
| mmFormer | 2018 | 77.61 | 85.78 | 89.64 | 29.91 | 14.26 | 1.89 | 2.86 | 5.39 | 6.93 |
| M3AE | 2018 | 75.5 | 84.5 | 90.1 | 30.7 | 11.8 | 0.2 | 0.1 | 0.1 | 4.4 |
| MMCFormer | 2018 | 80.1 | 87.4 | 89.0 | 29.4 | 19.6 | 0.5 | 0.9 | 0.7 | 2.2 |
| M2FTrans | 2018 | 80.61 | 85.67 | 89.73 | 30.82 | 9.19 | 0.34 | −0.21 | 0.21 | 1.73 |
| Missing as Masking | 2018 | 77.81 | 85.03 | 90.69 | 25.18 | 9.05 | 0.45 | 0.48 | 0.64 | 3.90 |

---

## Upstream Model Repositories Referenced

Public code listings referenced in the audit (reproducibility was not re-executed):

- **RFNet:** https://github.com/dyh127/RFNet
- **mmFormer:** https://github.com/YaoZhang93/mmFormer
- **M3AE:** https://github.com/ccarliu/m3ae
- **MMCFormer:** https://github.com/xmindflow/MMCFormer
- **M2FTrans:** https://github.com/Jun-Jie-Shi/M2FTrans
- **Missing as Masking:** No public repository was confirmed at the time of this audit.

---

## Scope, Limitations, and Citation Mapping

- This is a **targeted narrative review and purposive six-study audit**, not a systematic PRISMA review. Retrieval, deduplication, and independent screening totals were not recorded, and the inventory does not systematically cover IEEE Xplore, Scopus, Web of Science, or Embase.
- `evidence/sources.csv` preserves the original **103-record** background inventory. `evidence/citations.csv` maps the **93 references** cited in the revised manuscript (including `liucompute`, added as a separate BraTS 2020 timing/parameter reference: https://doi.org/10.21037/qims-2025-1913).
- Differences are computed from published group means only; paired patient-level variance/covariance and empty-mask scoring rules were not uniformly available across all six primary tables.

---

## Image Attribution

The aligned axial MRI contrast panels (`T1`, `T1c`, `T2`, `FLAIR`) displayed in the manuscript figures are cropped grayscale images reproduced from:

> Z. U. Abidin, R. A. Naqvi, A. Haider, H. S. Kim, D. Jeong, and S. W. Lee, "Recent Deep Learning-Based Brain Tumor Segmentation Models Using Multi-Modality Magnetic Resonance Imaging: A Prospective Survey," *Frontiers in Bioengineering and Biotechnology*, vol. 12, Art. no. 1392807, 2024, doi: `10.3389/fbioe.2024.1392807`.

Licensed under **Creative Commons Attribution 4.0 (CC BY 4.0)**.

---

## AI-Assistance Disclosure

In accordance with IEEE guidelines, AI assistance (OpenAI ChatGPT) was used to help draft and edit portions of the manuscript text, format references, organize supplementary documentation, and generate Python scripts for the comparison tables and vector figures. All extracted values and code outputs were checked against the published source tables, and the author takes full responsibility for the accuracy, originality, and interpretation of the work.

---


## License

Documentation and reproduction scripts in this repository are released under the **MIT License** (update if you prefer a different license). Third-party MRI panels remain under **CC BY 4.0**.
