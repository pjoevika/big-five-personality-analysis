# Technical portfolio summary

**How Distinct Are the Big Five?** — Vika Permata Joe, December 2026

This summary accompanies the [original final report](personality-structure-report.pdf) and [technical appendix](technical-appendix.pdf). It organizes the original research for portfolio readers; it is not a new peer-reviewed study.

## Research questions and data

The Big Five distinguishes Neuroticism (N), Extraversion (E), Openness (O), Agreeableness (A) and Conscientiousness (C). The project asks whether observed facet variation is low-dimensional, whether common factors align with these five domains, and how reproducible cross-domain multivariate relationships are.

The course-provided dataset derived from Johnson (2014) contains 145,388 completed IPIP-NEO-300 assessments from 2001–2011, 30 facet scores (six per domain, integers 10–50) and ten metadata fields. All facet scores are complete. There are no duplicate respondent IDs or identical full records; the one repeated facet profile is retained. Country is missing in 140 records, but demographic variables are not features in the multivariate models. The original report describes a young, predominantly US sample.

The R seed 437 generated a 70/30 split: 101,771 discovery and 43,617 validation respondents. Centering and scaling use discovery statistics. All model development uses discovery data. The validation sample is reserved for CCA.

## 1. Dimensionality: PCA

Eigendecomposition of the discovery correlation matrix identifies orthogonal directions of maximum standardized variance. The first component explains 24.69%, the first three 51.27%, and the first five 66.63%. The fifth and sixth eigenvalues are 2.1704 and 1.0207. Six components explain 70.03%, eleven explain 81.29%, and eighteen explain 91.08%.

The relative squared reconstruction error with five components is 33.37%. PCA components are uncorrelated by construction; this property cannot establish independence of underlying personality traits. Five components are a useful reference, not a uniquely demonstrated optimal rank. See [PCA results](../results/pca_variance.csv).

## 2. Common factors: EFA

The five-factor model represents the correlation matrix as common covariance plus diagonal uniqueness. Three extraction approaches were compared:

| Method | Common variance share | Relative Frobenius error | Minimum uniqueness |
|---|---:|---:|---:|
| PCA-based | 0.6663 | 0.1254 | 0.1716 |
| Iterated PCA | 0.6029 | 0.0917 | 0.1730 |
| Gaussian maximum likelihood | 0.6018 | 0.0939 | 0.1564 |

Iterated PCA converged after 22 iterations. Gaussian maximum likelihood was selected to maintain a consistent estimation framework for dimension and rotation comparisons, not because it minimized the relative Frobenius reconstruction error. Five-factor ML improved substantially over four factors (0.0939 versus 0.1938 relative error), while six factors reduced the error further (0.0734). The five-factor solution balances fit and theoretical interpretability.

After matching factor axes to theoretical domains, the original report showed:

| Solution | Dominant facet matches | Cross-loading facets |
|---|---:|---:|
| Unrotated PCA | 10/30 | 25 |
| Varimax PCA | 26/30 | 17 |
| Varimax EFA | 27/30 | 16 |
| Oblimin EFA | 28/30 | 13 |

A cross-loading is an absolute pattern loading of at least 0.30 on two or more axes. For oblimin EFA the two dominant-domain mismatches were Activity Level and Emotionality. Even with high dominant-domain agreement, overlap remained. The largest absolute estimated factor correlations were N–C (−0.280) and E–O (+0.267). These are model estimates, not formal tests of independence.

The extraction estimates and error comparisons were recalculated independently. The rotation and factor correlation tables are transcribed from the original archived analysis; GPArotation was not rerun here. See [extraction](../results/efa_estimation.csv), [dimension comparison](../results/efa_dimension_fit.csv), [rotation comparison](../results/rotation_comparison.csv) and [factor correlations](../results/factor_correlations.csv).

## 3. Multivariate interdependence: CCA

CCA models two 12-facet blocks: E+A and N+C (excluding Openness). Whitening the two within-block covariance matrices followed by singular value decomposition of the whitened cross-covariance matrix yields paired directions and canonical correlations.

To test internal reproducibility, discovery coefficients are applied unchanged to validation respondents (using discovery preprocessing). A separate refit to the validation block data checks whether the canonical patterns recover similar correlations and structure loadings. Structure loadings are correlations between observed facets and their corresponding canonical scores.

| Pair | Discovery | Held-out fixed | Validation refit | Loading agreement |
|---|---:|---:|---:|---:|
| 1 | 0.8410 | 0.8416 | 0.8419 | 0.9996 |
| 2 | 0.7917 | 0.7930 | 0.7933 | 0.9992 |
| 3 | 0.6545 | 0.6552 | 0.6554 | 0.9994 |

The discovery squared canonical correlations are approximately 70.73%, 62.67% and 42.83%: shared variance between the corresponding pairs of optimized scores, not aggregate variance explained in either 12-facet block. The leading patterns were interpreted as social confidence/engagement and emotional adjustment/personal efficacy, social responsibility and behavioural regulation, and a more heterogeneous interpersonal affect/activation pattern. These are descriptive interpretations of loading profiles, not established psychological mechanisms.

The fixed-direction held-out results closely match discovery; the refit produces highly similar leading loading patterns. The validation remains internal to the same questionnaire and sampling mechanism. See [CCA aggregate results](../results/cca_validation.csv).

## Interpretation and boundaries

The results support an interpretable five-domain framework while showing substantial residual variation, cross-loadings, and cross-domain associations. They neither invalidate the Big Five nor establish five fully independent latent traits. EFA factor correlations and CCA score correlations are distinct statistical quantities and should not be compared as though they measured the same association.

Limitations include voluntary self-report participation, complete-response selection, skewed demographic coverage, bounded facet scores, the inventory's design around the Five-Factor Model, lack of item-level reliability assessment, and lack of external or measurement-invariance validation. Cross-sectional associations do not demonstrate causation.

## Reproducibility and attribution

Original analysis: Vika Permata Joe. See the original report's AI acknowledgement (pp. 19–20). Original figures and archived reports are retained; the student identifier is redacted. Portfolio organization and the independent numeric verification/CCA chart were added after the original work. The original R Markdown was adapted only to read from the private local data folder and remove the student ID; its full knit and EFA rotations were not rerun. The Python audit verifies the main non-rotation numeric results against original rounded values.

Reference: Johnson, J. A. (2014). Measuring thirty facets of the Five Factor Model with a 120-item public domain inventory: Development of the IPIP-NEO-120. *Journal of Research in Personality, 51*, 78–89. https://doi.org/10.1016/j.jrp.2014.05.003. Course-provided derivative dataset: STAD37 (2026), `johnson2014_ipip300_facets.csv`. Additional references appear in the original report.
