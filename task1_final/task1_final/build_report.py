"""Build the sales performance workbook from a raw sales CSV.

Usage: python build_report.py [input.csv] [output.xlsx]
"""
import sys
from io import BytesIO
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # draw charts without opening a window
import matplotlib.pyplot as plt
import pandas as pd
from openpyxl.drawing.image import Image
from openpyxl.styles import Alignment, Font, PatternFill

BASE = Path(__file__).parent
COLUMNS = ["order_id", "order_date", "region", "salesperson", "product", "quantity", "unit_price"]


def load(path):
    df = pd.read_csv(path)
    missing = set(COLUMNS) - set(df.columns)
    if missing:
        sys.exit(f"Missing columns: {', '.join(sorted(missing))}")
    before = len(df)
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    for col in ["region", "salesperson", "product"]:
        df[col] = df[col].str.strip()
    df = df.dropna(subset=COLUMNS).drop_duplicates(subset=COLUMNS).copy()
    if df.empty:
        sys.exit("No valid rows found")
    print(f"Loaded {len(df)} rows ({before - len(df)} bad/duplicate rows removed)")
    df["sales"] = df["quantity"] * df["unit_price"]
    df["month"] = df["order_date"].dt.strftime("%Y-%m")
    return df


def totals(df, key):
    return df.groupby(key)["sales"].sum().sort_values(ascending=False).reset_index()


def style(ws, header_row=1):
    for cell in ws[header_row]:
        if cell.value is not None:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="1F4E78")
            cell.alignment = Alignment(horizontal="center")
    for col in ws.columns:
        ws.column_dimensions[col[0].column_letter].width = 18
    for row in ws.iter_rows(min_row=header_row + 1):
        for cell in row:
            if isinstance(cell.value, (int, float)):
                cell.number_format = "#,##0"


def add_chart(ws, table, kind, title, anchor):
    """Draw the chart as a picture so it looks the same in every spreadsheet app."""
    fig, ax = plt.subplots(figsize=(7, 2.9), dpi=100)
    x, y = table.iloc[:, 0].astype(str), table["sales"] / 1e6
    if kind == "bar":
        ax.bar_label(ax.bar(x, y, color="#4F81BD"), fmt="%.1f", fontsize=9)
        ax.margins(y=0.12)
    else:
        ax.plot(x, y, marker="o", color="#4F81BD")
        ax.set_ylim(0, y.max() * 1.15)
        ax.tick_params(axis="x", rotation=45)
    ax.set_title(title, fontweight="bold")
    ax.set_ylabel("Sales (INR million)")
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    buffer = BytesIO()
    fig.savefig(buffer, format="png")
    plt.close(fig)
    ws.add_image(Image(buffer), anchor)


def build(df, out):
    by_product, by_region, by_rep = (totals(df, k) for k in ["product", "region", "salesperson"])
    monthly = df.groupby("month")["sales"].sum().reset_index()
    monthly["change"] = monthly["sales"].diff()
    monthly["change_%"] = (monthly["sales"].pct_change() * 100).round(1)
    pivot = df.pivot_table(index=["region", "salesperson"], columns="product", values="sales",
                           aggfunc="sum", fill_value=0, margins=True, margins_name="Total").reset_index()

    sheets = {
        "Pivot": pivot, "By Product": by_product, "By Region": by_region,
        "By Salesperson": by_rep, "Top 10 Products": by_product.head(10),
        "Top 5 Salespeople": by_rep.head(5), "Month over Month": monthly,
        "Raw Data": df.drop(columns="month").assign(order_date=df["order_date"].dt.date),
    }
    with pd.ExcelWriter(out, engine="openpyxl") as writer:
        summary = writer.book.create_sheet("Summary", 0)
        for name, table in sheets.items():
            table.to_excel(writer, sheet_name=name, index=False)
            style(writer.sheets[name])
            writer.sheets[name].freeze_panes = "A2"

        summary["A1"] = "Sales Performance Summary"
        summary["A1"].font = Font(bold=True, size=16)
        latest = monthly.iloc[-1]
        rows = [
            ("Period", f"{df['order_date'].min():%d %b %Y} to {df['order_date'].max():%d %b %Y}"),
            ("Total sales (INR)", int(df["sales"].sum())),
            ("Orders", df["order_id"].nunique()),
            ("Average order value (INR)", round(df.groupby("order_id")["sales"].sum().mean())),
            ("Top product", by_product.iloc[0, 0]),
            ("Top region", by_region.iloc[0, 0]),
            ("Top salesperson", by_rep.iloc[0, 0]),
            (f"{latest['month']} vs previous month",
             "N/A" if pd.isna(latest["change_%"]) else f"{latest['change_%']:+.1f}%"),
        ]
        for r, (label, value) in enumerate(rows, start=3):
            summary.cell(r, 1, label).font = Font(bold=True)
            cell = summary.cell(r, 2, value)
            cell.alignment = Alignment(horizontal="right")
            if isinstance(value, int):
                cell.number_format = "#,##0"
        summary.column_dimensions["A"].width = 30
        summary.column_dimensions["B"].width = 28
        add_chart(summary, by_region, "bar", "Sales by Region", "A12")
        add_chart(summary, monthly, "line", "Monthly Sales", "A28")
        summary.page_setup.fitToWidth = summary.page_setup.fitToHeight = 1
        summary.sheet_properties.pageSetUpPr.fitToPage = True
        writer.book.active = 0
    print("Report saved:", out)


if __name__ == "__main__":
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else BASE / "data" / "sales_raw.csv"
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else BASE / "output" / "sales_report.xlsx"
    dst.parent.mkdir(parents=True, exist_ok=True)
    build(load(src), dst)
