# How Distinct Are the Big Five?

**A multivariate investigation of personality structure and interdependence**

Vika Permata Joe · University of Toronto · Multivariate Analysis (STA437 / STAD37) · Fall 2026

In an introductory psychology lecture, I encountered the idea that the Big Five are uncorrelated dimensions. It made me wonder whether being conceptually distinct necessarily means being statistically independent. Combining my interests in statistics and human behaviour, I investigated this question using personality facet scores from a large online assessment dataset. Rather than attempting to prove or disprove the Big Five, I examined how well the five-domain framework describes empirical variation and where its dimensions overlap.

[Read the original research report (PDF)](big-five-main-folders/report/personality-structure-report.pdf) · [Explore the technical appendix (PDF)](big-five-main-folders/report/technical-appendix.pdf) · [Read the technical portfolio summary](big-five-main-folders/report/portfolio-report.md) · [View the R analysis](big-five-main-folders/scripts/personality-analysis.Rmd)

## Project at a glance

| Data | Analytical design |
|---|---|
| **145,388** respondents | 70% discovery / 30% validation |
| **30** personality facets across five domains | 101,771 discovery respondents |
| IPIP-NEO-300 facet scores, 2001–2011 | 43,617 held-out respondents |
| All facet scores complete | PCA · EFA · CCA |

## Research approach

1. **Principal component analysis (PCA):** examine how much observed variation can be represented by a small number of components.
2. **Exploratory factor analysis (EFA):** compare common-factor extraction methods and orthogonal versus oblique rotations to evaluate theoretical alignment and overlap.
3. **Canonical correlation analysis (CCA):** quantify multivariate relationships between Extraversion + Agreeableness and Neuroticism + Conscientiousness, then evaluate the leading associations using held-out respondents.

## Key findings

### Five dimensions capture a useful, but incomplete, summary

The first five principal components explained **66.63%** of standardized facet variance. Six eigenvalues exceeded one, and nearly one-third of total standardized variance lay outside the five-component representation. Five dimensions provide an interpretable benchmark, not evidence that all variation is captured or that underlying traits are independent.

![Original cumulative explained variance chart](big-five-main-folders/assets/figures/fig-cumulative.png)

### Theoretical domains are recognizable, but overlap

The five-factor oblimin-rotated EFA aligned 28 of 30 dominant facet loadings with their theoretical domains (**93.33%**), compared with 27 of 30 for varimax EFA. Nevertheless, 13 facets loaded substantially (absolute loading at least 0.30) on two or more factors. Estimated factor correlations included Neuroticism–Conscientiousness (−0.280) and Extraversion–Openness (+0.267). These patterns suggest overlap within this fitted model rather than statistical independence of all domains.

![Original varimax versus oblimin factor loading chart](big-five-main-folders/assets/figures/fig-efa-loadings.png)

### Cross-domain relationships replicate within the dataset

The leading three CCA associations were highly similar when discovery directions were applied to respondents not used for model estimation. Refitting CCA in the validation sample also yielded closely matching structure-loading patterns.

| Canonical pair | Discovery | Held-out, fixed directions | Validation refit | Loading agreement |
|---|---:|---:|---:|---:|
| 1 | 0.8410 | 0.8416 | 0.8419 | 0.9996 |
| 2 | 0.7917 | 0.7930 | 0.7933 | 0.9992 |
| 3 | 0.6545 | 0.6552 | 0.6554 | 0.9994 |

![Discovery, held-out and refitted correlations for leading canonical pairs](big-five-main-folders/assets/figures/cca-validation.png)

These are associations between pairs of optimized linear scores, not proportions of all personality variance explained, causal effects or external validation. Openness was not included in these CCA blocks.

## My contribution

This was an individual academic project. I developed the research questions, designed the analysis across PCA, EFA and CCA, interpreted the results in psychological context, assessed model fit and internal validation, and prepared the report and visualizations. The original report includes an AI acknowledgement (pp. 19–20), documenting assistance with writing, code, interpretation, visualization and organization. The portfolio summary, packaging and independent numerical audit were added subsequently.

## Tools

R · R Markdown · ggplot2 · GPArotation · hexbin · eigendecomposition · singular value decomposition · factor rotation · held-out validation

## Scope and limitations

The data come from voluntary, cross-sectional self-report assessments, with a young, predominantly US sample and complete-questionnaire selection. The inventory was designed around the Big Five framework. The analysis does not establish causal effects, measurement invariance, latent independence or generalization to new populations. The held-out evaluation applies to CCA within the same dataset rather than independent external data or all PCA/EFA decisions.

## Repository guide

The analysis lives in [big-five-main-folders/](big-five-main-folders/). To reproduce the work locally, open that directory first and follow the instructions in its [script guide](big-five-main-folders/scripts/README.md).

| Location | Contents |
|---|---|
| [scripts/](big-five-main-folders/scripts/) | Original R Markdown (portable local data path and student ID removed); independent Python verification script |
| [report/](big-five-main-folders/report/) | Original final report and technical appendix (student ID redacted), portfolio technical summary |
| [results/](big-five-main-folders/results/) | Aggregate numeric tables; original rotation results distinguished from independently recalculated metrics |
| [assets/figures/](big-five-main-folders/assets/figures/) | Original graphics and an independent aggregate CCA figure |
| [private-data/](big-five-main-folders/private-data/) | Instructions for authorized access to the original course dataset |

The original respondent-level dataset is **not redistributed**. The project can be reviewed using the reports, code, charts and aggregate results without access to the raw dataset. See [reproduction instructions](big-five-main-folders/scripts/README.md). The independent Python audit reproduced the original split, PCA, EFA extraction and Gaussian ML fit, and CCA validation; the original full R Markdown and EFA rotations were not independently rerun in the packaging environment.

Data source: course-provided IPIP-NEO-300 facet dataset derived from Johnson (2014), as cited in the [original report](big-five-main-folders/report/personality-structure-report.pdf).
