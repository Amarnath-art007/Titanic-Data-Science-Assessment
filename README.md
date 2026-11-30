# Titanic Data Science Fundamentals Assessment

This repository contains the Python implementation for the Titanic passenger dataset assessment.

## Project contents
- `titanic_analysis.py` — complete Python workflow for exploration, cleaning, IQR outlier detection, exports and plots.
- `Titanic_Analysis.ipynb` — notebook entry point that runs the analysis script.
- `requirements.txt` — required Python packages.
- `Titanic_Dataset.xlsx` — original input dataset (add this file to the repository root before running).
- `Titanic_Cleaned.csv` and `Titanic_Cleaned.xlsx` — generated cleaned datasets.
- `charts/` — generated chart images.

## Run locally
```bash
pip install -r requirements.txt
python titanic_analysis.py
```
Or open `Titanic_Analysis.ipynb` in Jupyter Notebook / VS Code and run it.

## Cleaning performed
- Fill missing `Age` values with the median.
- Fill missing `Cabin` values with `Unknown`.
- Fill missing `Embarked` values with the mode.
- Identify Age and Fare outliers with the IQR method; do not automatically remove potentially valid observations.
- Add `FamilySize = SibSp + Parch + 1`.

## Visualizations
Survival count; survival by gender; survival by passenger class; age distribution; survival by embarkation location; fare by survival; survival by family size; age by survival and gender; survival rate by class; numeric correlation heatmap.

**Note:** The report document is intentionally not included because this repository is for the code, data and visual outputs rather than the Word report.
