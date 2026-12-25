# Reproduce the analysis

The raw course-provided dataset is not included because it contains respondent-level information. If you have authorized access, place the unchanged original CSV at `private-data/johnson2014_ipip300_facets.csv`. See [data access notes](../private-data/README.md).

## Original R workflow

The original R Markdown file is preserved except for the local dataset path and removal of the student ID. The source uses R packages ggplot2, knitr, hexbin, scales and GPArotation. Install R (original work used R 4.5.x), Pandoc/R Markdown, and packages; a LaTeX installation with XeLaTeX is needed for a PDF knit.

From the repository root, in R:

```r
install.packages(c("rmarkdown", "knitr", "ggplot2", "hexbin", "scales", "GPArotation"))
rmarkdown::render("scripts/personality-analysis.Rmd", output_format = "html_document")
# With XeLaTeX installed, use output_format = "pdf_document" instead.
```

The document expects the working directory to be its own scripts folder (R Markdown default). Original ggsave calls generate figures in that folder; these are ignored by Git. Review newly generated output for privacy before sharing.

## Independent numerical check (portfolio addition)

Python 3 with NumPy, pandas and SciPy is required.

```bash
python -m pip install -r scripts/requirements.txt
python scripts/verify_results.py
```

The audit uses R-compatible seeded sampling, recomputes the discovery correlation matrix, PCA, iterated factor extraction and Gaussian ML fits, and leading CCA correlations and loading agreement. It checks the rounded values reported in the original analysis and compares the aggregate tables. It does not export respondent records or rerun GPArotation. To audit data held elsewhere use `--data /path/to/authorized.csv`; to regenerate the five numerical CSVs use `--write-tables`. Rotation and factor-correlation tables are archived reported values and are not rewritten by the audit.

The Python audit ran successfully when packaging this repository. The R Markdown knit and oblimin/varimax rotation outputs are preserved from the original project rather than rerun in this environment.

For the portfolio CCA comparison figure (aggregate data only), install matplotlib and run `python scripts/plot_validation.py`.
