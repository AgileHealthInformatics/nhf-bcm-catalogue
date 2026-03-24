# Quarto site scaffold for the NHF Business Capability Catalogue

## What is included

- `_quarto.yml` configured for a searchable GitHub Pages site
- `index.qmd` home page
- `catalogue.qmd` full hierarchy page
- `capabilities/` one page per capability
- `data/capabilities.csv` as the publication source
- `scripts/generate_pages.py` to regenerate pages after updating the CSV

## To publish

1. Install Quarto.
2. Open this folder in a terminal.
3. Run `quarto render`.
4. Commit the folder to GitHub.
5. Configure GitHub Pages to publish from the `docs` folder on the default branch.

## To update after a model change

1. Replace `data/capabilities.csv` with the updated cleaned CSV.
2. Run `python scripts/generate_pages.py`
3. Run `quarto render`
4. Commit and push.
