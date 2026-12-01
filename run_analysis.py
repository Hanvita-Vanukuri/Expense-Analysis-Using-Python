from pathlib import Path
import pandas as pd
from analysis import clean_expenses, category_totals, save_bar_chart

ROOT = Path(__file__).resolve().parent

def main():
    original = pd.read_csv(ROOT / "expenses.csv")
    cleaned = clean_expenses(original)
    totals = category_totals(cleaned)
    cleaned.to_csv(ROOT / "clean.csv", index=False)
    totals.rename("total_amount").to_csv(ROOT / "category_totals.csv", header=True)
    save_bar_chart(totals, ROOT / "category_expenses.png")
    print(f"Original records: {len(original)}")
    print(f"Cleaned records: {len(cleaned)}")
    print(f"Duplicate rows removed: {len(original) - len(original.drop_duplicates())}")
    print("\\nCategory-wise totals (₹):")
    print(totals.to_string())

if __name__ == "__main__":
    main()
