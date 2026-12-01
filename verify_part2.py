"""Recompute retail metrics from the local CSV and check captured Genie Code claims."""

import argparse
import json
import os
from decimal import Decimal
from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.ticker import StrMethodFormatter


ROOT = Path(__file__).resolve().parent
DATA_ROOT = Path(os.environ.get("CMPE255_DATA_ROOT", ROOT / "data/raw")).expanduser()
DEFAULT_DATA = DATA_ROOT / "timeseries/retail_sales_dataset.csv"
DEFAULT_OUTPUT = ROOT / "part2_evidence"


def retail_reference(data_path):
    raw = pd.read_csv(data_path)
    dates = pd.to_datetime(raw["Date"], format="%Y-%m-%d", errors="coerce")
    observed_dates = pd.DatetimeIndex(dates.dropna().unique()).sort_values()
    calendar = pd.date_range(observed_dates.min(), observed_dates.max(), freq="D")
    missing_dates = calendar.difference(observed_dates)
    category = raw.groupby("Product Category", dropna=False)["Total Amount"].agg(["size", "sum"])
    by_date = raw.groupby(dates)["Total Amount"].sum(min_count=1)
    by_year = raw.groupby(dates.dt.year)["Total Amount"].agg(["size", "sum"])
    amount_mismatch = raw["Total Amount"].ne(raw["Quantity"] * raw["Price per Unit"])

    rows = [
        ("transactions", len(raw), "All rows in the transaction CSV"),
        ("observed_dates", len(observed_dates), "Distinct parseable transaction dates"),
        ("calendar_days", len(calendar), "Inclusive first-to-last observed date range"),
        ("missing_dates", len(missing_dates), "Dates within that range with no recorded transaction"),
        ("observed_zero_sales_dates", by_date.eq(0).sum(), "Dates with at least one recorded transaction and a recorded total of zero"),
        ("total_sales", raw["Total Amount"].sum(), "Sum of Total Amount across all transactions"),
        ("null_cells", raw.isna().sum().sum(), "Null cells across all CSV fields"),
        ("duplicate_rows", raw.duplicated().sum(), "Exact repeats across all CSV columns"),
        ("amount_mismatches", amount_mismatch.sum(), "Rows where Total Amount differs from Quantity times Price per Unit"),
        ("unique_customer_ids", raw["Customer ID"].nunique(), "Distinct non-null customer IDs in the CSV"),
        ("quantity_price_combinations", len(raw[["Quantity", "Price per Unit"]].drop_duplicates()), "Distinct Quantity and Price per Unit pairs"),
    ]
    for name, count, amount in category.itertuples():
        rows.append((f"category_transactions:{name}", count, f"Transaction rows for Product Category {name}"))
        rows.append((f"category_sales:{name}", amount, f"Sum of Total Amount for Product Category {name}"))
    for year, count, amount in by_year.itertuples():
        year = int(year)
        rows.append((f"transactions_year:{year}", count, f"Transaction rows dated in calendar year {year}"))
        rows.append((f"sales_year:{year}", amount, f"Sum of Total Amount for transaction dates in calendar year {year}"))
    reference = pd.DataFrame(rows, columns=["metric", "pandas_value", "scope"]).set_index("metric")
    return reference, category["sum"]


def save_reference_chart(sales_by_category, output_path):
    totals = sales_by_category.sort_values()
    fig, ax = plt.subplots(figsize=(7.6, 3.4), layout="constrained")
    bars = ax.barh(totals.index, totals, color="#16857A")
    ax.bar_label(bars, labels=[f"{amount:,.0f}" for amount in totals], padding=5)
    ax.set(xlabel="Recorded sales (reported units)", title="Retail sales by product category")
    ax.set_xlim(0, totals.max() * 1.2)
    ax.text(.0, 1.13, "Independent pandas reference · original transaction CSV",
            transform=ax.transAxes, color="#526173", fontsize=9)
    ax.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="x", alpha=.2)
    fig.savefig(output_path, dpi=130)
    plt.close(fig)


def compare_claims(claim_path, reference):
    claims = json.loads(claim_path.read_text(encoding="utf-8"), parse_float=Decimal)
    if not isinstance(claims, list) or not claims:
        raise ValueError("Provide a JSON list of recorded numeric claims.")

    rows = []
    for claim in claims:
        if not isinstance(claim, dict) or not {"metric", "value", "quote"} <= claim.keys():
            raise ValueError("Each claim needs metric, value, and quote fields.")
        metric, value, quote = claim["metric"], claim["value"], claim["quote"]
        if not isinstance(metric, str) or metric not in reference.index:
            raise ValueError(f"Unknown metric {metric!r}. Use a metric key from pandas_reference.csv.")
        if type(value) not in (int, Decimal) or not Decimal(value).is_finite():
            raise ValueError(f"Use a finite JSON number for {metric!r}.")
        if not isinstance(quote, str) or not quote.strip():
            raise ValueError(f"Supply the exact agent quotation for {metric!r}.")
        expected = Decimal(str(reference.at[metric, "pandas_value"]))
        difference = Decimal(value) - expected
        rows.append({
            "metric": metric,
            "agent_quote": quote,
            "agent_value": value,
            "pandas_value": expected,
            "agent_minus_pandas": difference,
            "agrees": difference == 0,
            "pandas_scope": reference.at[metric, "scope"],
        })
    return pd.DataFrame(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--claims", type=Path, help="JSON list transcribed from the live Genie Code answer")
    args = parser.parse_args()

    reference, sales_by_category = retail_reference(args.data)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    reference.to_csv(args.output_dir / "pandas_reference.csv")
    save_reference_chart(sales_by_category, args.output_dir / "pandas_category_sales.png")
    print(reference["pandas_value"].to_string())

    if args.claims is None:
        print("Independent reference written. Use --claims to compare the recorded Genie Code answer.")
        return

    comparison = compare_claims(args.claims, reference)
    comparison.to_csv(args.output_dir / "claim_comparison.csv", index=False)
    print(comparison[["metric", "agent_value", "pandas_value", "agent_minus_pandas", "agrees"]]
          .to_string(index=False))
    for row in comparison.loc[~comparison["agrees"]].itertuples(index=False):
        print(f'Discrepancy in “{row.agent_quote}”')
        print(f"  Agent {row.agent_value}, pandas {row.pandas_value} ({row.pandas_scope}).")
    distinct = comparison["metric"].nunique()
    print(f"Compared {distinct} distinct metrics. {len(comparison) - comparison['agrees'].sum()} claim(s) differ.")
    if distinct < 2:
        print("Capture a claim about a second distinct metric for the assignment.")


if __name__ == "__main__":
    main()
