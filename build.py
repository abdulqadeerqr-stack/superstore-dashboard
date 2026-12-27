"""Build the dashboard: read the orders, pack them as JSON and write one HTML page."""
import json
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
DIMENSIONS = ["Region", "Segment", "Category", "Sub-Category", "State"]


def load(path=HERE / "data" / "superstore.csv"):
    df = pd.read_csv(path, parse_dates=["Order Date"])
    return df.drop_duplicates().dropna(subset=["Order Date", "Sales", "Profit"])


def pack(df):
    """Store text columns as numbers that point into a list of names. This keeps the page small."""
    names, columns = {}, {}
    for column in DIMENSIONS:
        codes, labels = pd.factorize(df[column], sort=True)
        names[column], columns[column] = labels.tolist(), codes.tolist()
    columns["Order"] = pd.factorize(df["Order ID"])[0].tolist()
    columns["Year"] = df["Order Date"].dt.year.tolist()
    columns["Month"] = df["Order Date"].dt.month.tolist()
    columns["Discount"] = df["Discount"].tolist()
    columns["Sales"] = df["Sales"].round(2).tolist()
    columns["Profit"] = df["Profit"].round(2).tolist()
    return {"names": names, "columns": columns}


def build(df):
    # Escape "<" so no value in the data can close the script tag.
    data = json.dumps(pack(df), separators=(",", ":")).replace("<", "\\u003c")
    return (HERE / "template.html").read_text(encoding="utf-8").replace("__DATA__", data)


if __name__ == "__main__":
    orders = load()
    page = HERE / "docs" / "index.html"
    page.write_text(build(orders), encoding="utf-8")
    print(f"Wrote {page.relative_to(HERE)} with {len(orders):,} order lines ({page.stat().st_size / 1024:.0f} KB)")
