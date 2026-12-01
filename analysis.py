from pathlib import Path
from typing import Union
import pandas as pd
import matplotlib.pyplot as plt

REQUIRED_COLUMNS = ["date", "category", "description", "amount", "payment_method"]

def clean_expenses(data: pd.DataFrame) -> pd.DataFrame:
    if data is None:
        raise ValueError("Input data cannot be None.")
    if data.empty:
        return pd.DataFrame(columns=REQUIRED_COLUMNS)
    missing = [c for c in REQUIRED_COLUMNS if c not in data.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    df = data[REQUIRED_COLUMNS].copy().drop_duplicates()
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    df.loc[df["amount"] < 0, "amount"] = pd.NA
    valid = df["amount"].dropna()
    replacement = float(valid.median()) if not valid.empty else 0.0
    df["amount"] = df["amount"].fillna(replacement).astype(float)
    for col in ["date", "category", "description", "payment_method"]:
        missing_value = "Unknown" if col == "date" else "Uncategorized" if col == "category" else "Not provided"
        df[col] = df[col].fillna(missing_value).astype(str).str.strip()
        df.loc[df[col] == "", col] = missing_value
    df["category"] = df["category"].str.title()
    return df.reset_index(drop=True)

def category_totals(cleaned: pd.DataFrame) -> pd.Series:
    if cleaned.empty:
        return pd.Series(dtype="float64", name="amount")
    return cleaned.groupby("category")["amount"].sum().sort_values(ascending=False)

def save_bar_chart(totals: pd.Series, output_path: Union[str, Path]) -> None:
    plt.figure(figsize=(9, 5))

    if totals.empty:
        plt.text(0.5, 0.5, "No expense data available",
                 ha="center", va="center")
        plt.xticks([])
        plt.yticks([])
    else:
        bars = plt.bar(totals.index, totals.values)

        for bar in bars:
            height = bar.get_height()
            plt.text(
                bar.get_x() + bar.get_width() / 2,
                height,
                f"₹{height:.2f}",
                ha="center",
                va="bottom"
            )

        plt.xlabel("Expense Category")
        plt.ylabel("Total Amount (₹)")
        plt.title("Category-wise Expense Totals")
        plt.xticks(rotation=25, ha="right")
        plt.grid(axis="y", linestyle="--", alpha=0.35)

    plt.tight_layout()
    plt.savefig(output_path, dpi=160)
    plt.close()