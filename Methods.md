# Supplementary methods and data dictionary

## Scope
The evidence map combines a fixed background bibliography and a targeted update on 21 December 2026. It is a narrative synthesis. No complete prospective search history exists for the original bibliography. The web expansion used the exact search strings in searches.csv, including searches restricted to PubMed pages. Keys identify articles added through each query. Blank keys indicate a search without a separately added record. Multiple queries can retrieve the same study. Search result order changes, so use the identifiers to reconstruct the cited set. The searches do not define a population for a PRISMA flow diagram.

## Reconstruct the selection
1. Use citations.csv for revised numbering and sources.csv to map original citation numbers to LaTeX keys. The role column identifies the six reports and two clinical analyses used quantitatively. The other records supply context, architectures, datasets and evaluation methods. Selection is purposive. The model panel was chosen to extend an existing mmFormer example across different mechanisms. It is not an exhaustive search of all eligible papers.
2. For each of the six reports, read the first main comparison table. Select the proposed model's own results, exclude reproduced baselines, prefer BraTS 2018 where present in that table, and otherwise use the reported BraTS 2020 results. Check that ET, TC and WT are available for full input, missing T1c only and missing FLAIR only. Exclude aggregates over missingness patterns. Read masks by name because sequence order varies.
3. In RFNet Table 1 the final column of each region block is Ours. Complete means WT. Use the 2020 results, not Table 5 averages. In mmFormer use the three Ours columns of arXiv 2206.02425v2. In M3AE use the M3AE mean before the plus/minus sign in each block. In MMCFormer use the MMC columns, where Complete means WT. In M2FTrans use the M2FTrans rows for the three specified columns in Table I on journal page 385. In Missing as Masking use Ours for each region in Table 1, using the first mask column for FLAIR.
4. sequence_scores.csv contains the 54 source means. Run python evidence/contrasts.py from the project root with Python 3. It generates evidence/rows.tex with 36 differences (three regions by two omissions by six models) and checks the mmFormer overlap against the 15-subset extraction in dice.csv. A negative value denotes higher reported Dice after omission. Differences inherit source rounding. Scores do not provide paired uncertainty or a test of equivalence.
5. clinical_cases.csv records both external clinical examples. PRIME uses observed proportions from paired reads. I-SPY 2 compares feature sets. Its subgroup belongs to the same cohort. Neither is a segmentation experiment. Consult the linked abstracts for confidence intervals. Do not infer a paired confidence interval by subtracting marginal intervals.

No patient data, fitted models or independent replications are included. Extraction is from published summary tables and clinical reports.

## Additional checks for the revision
The 103-record inventory retains the original review keys. The additional timing reference (liucompute, https://doi.org/10.21037/qims-2025-1913, Table 6) supplies only implementation measurements. It does not enter the Dice panel. Repository links indicate public code listings, without testing reproducibility.

- RFNet https://github.com/dyh127/RFNet
- mmFormer https://github.com/YaoZhang93/mmFormer
- M3AE https://github.com/ccarliu/m3ae
- MMCFormer https://github.com/xmindflow/MMCFormer
- M2FTrans https://github.com/Jun-Jie-Shi/M2FTrans

Run python evidence/plot.py with NumPy and Matplotlib to rebuild loss.pdf in the parent directory. Compile main.tex twice with pdfLaTeX. All derived inputs are prebuilt.

## Interpretation of the lab revision
Selection.pdf maps the original evidence inventory to its three uses. Bibliographic corrections apply to main.tex. The source inventory preserves the original citation strings and numbers for traceability.

The mmFormer cohort size is given in the experiments section of https://arxiv.org/pdf/2206.02425. The counts from the separate implementation comparison by Liu et al. cannot establish the original partition. MMCFormer describes 250 cases in https://proceedings.mlr.press/v227/karimijafarbigloo24b/karimijafarbigloo24b.pdf. Missing as Masking describes training and validation at https://papers.miccai.org/miccai-2024/paper/0067_paper.pdf. No repository for the latter was confirmed in this audit.

The extraction contains group means only. Do not impute patient-level variance from dispersion across models. Empty-mask rules were not established consistently. Before reproducing patient-level results, record the evaluation code version, handling of both-empty masks, handling of false positives on empty references, and any postprocessing threshold.

The standalone S1 archive contains the evidence folder. Its scripts run independently of the manuscript. The full LaTeX package additionally includes main.tex and the compiled figures.
