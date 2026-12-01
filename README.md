# Week 1 Mini-Lab: Expense Data Cleaning and Analysis

## Objective
Clean and analyse a fictional expense dataset using Python, NumPy, Pandas and Matplotlib.

## Files
- `expenses.csv`: original 16-row fictional dataset with missing values and one exact duplicate.
- `analysis.py`: reusable cleaning, aggregation and chart functions.
- `run_analysis.py`: runs the complete workflow.
- `clean.csv`: cleaned output.
- `category_totals.csv`: category-wise spending totals.
- `category_expenses.png`: labelled bar chart.
- `test_analysis.py`: automated normal and boundary tests.
- `testing_evidence.txt`: captured test results and dataset checks.

## Setup and execution
Python 3.9 or newer is recommended.

```bash
python3 -m venv .venv
source .venv/bin/activate
# Windows: .venv\\Scripts\\activate
python -m pip install -r requirements.txt
python run_analysis.py
```

Run automated tests:

```bash
python -m unittest -v
```

## Cleaning rules
1. Remove exact duplicate rows.
2. Convert amounts to numeric values. Invalid text and negative values become missing.
3. Fill missing amounts with the median of valid amounts; if no valid amount exists, use 0.
4. Fill missing categories with `Uncategorized`, dates with `Unknown`, and missing descriptions/payment methods with `Not provided`.
5. Trim whitespace and standardize category names to title case.

## Observations
- The original dataset has 16 records and includes missing values plus one exact duplicate.
- Duplicate removal prevents the repeated transaction from inflating the totals.
- Missing amount values are replaced using the median of valid amounts.
- Category-wise totals are saved to `category_totals.csv`; the chart displays the same totals with rupee labels.

## Testing evidence
Execute `python -m unittest -v`. Seven tests cover duplicate removal, missing-value handling, aggregation, empty input, all-missing amounts, negative/non-numeric amounts, missing required columns and `None` input. The captured run is in `testing_evidence.txt`.

## Limitations
- The records are fictional and the dataset is small.
- Median imputation is a basic teaching approach and may distort some real-world financial data.
- Exact duplicate rows are assumed to be accidental; genuinely separate purchases with identical fields could be removed.
- Dates are retained as text because date-based analysis is outside this mini-lab's scope.
- The chart compares totals but does not explain spending behaviour.

## Privacy
No real personal transactions, credentials, account numbers or confidential information are included.
