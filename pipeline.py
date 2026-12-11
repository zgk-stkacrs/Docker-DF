"""Category revenue pipeline.

Extract: payments from Pagila, joined to the film category of each rental.
Transform: total revenue, rental count and average payment per category and month.
Load: write the result to a CSV file in the output folder.

Every setting comes from environment variables, so the same code runs
on your laptop (settings read from .env) and in a container (settings
passed in by Docker with --env-file or by docker compose).
"""

import os
import sys
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

EXTRACT_SQL = """
SELECT
    p.payment_id,
    TO_CHAR(p.payment_date, 'YYYY-MM') AS month,
    p.amount,
    c.name AS category
FROM main.payment AS p
JOIN main.rental AS r ON r.rental_id = p.rental_id
JOIN main.inventory AS i ON i.inventory_id = r.inventory_id
JOIN main.film_category AS fc ON fc.film_id = i.film_id
JOIN main.category AS c ON c.category_id = fc.category_id
"""


def get_settings():
    """Read settings from environment variables. Stop early if one is missing."""
    load_dotenv()  # reads .env if there is one; does nothing inside the container
    required = ["DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD"]
    missing = [name for name in required if not os.getenv(name)]
    if missing:
        sys.exit(f"Missing settings: {', '.join(missing)}. Did you pass the .env file?")
    settings = {name: os.getenv(name) for name in required}
    settings["REPORT_MONTH"] = os.getenv("REPORT_MONTH", "")  # e.g. 2022-05; empty = all months
    settings["OUTPUT_DIR"] = os.getenv("OUTPUT_DIR", "output")
    return settings


def extract(settings):
    url = (
        f"postgresql+psycopg2://{settings['DB_USER']}:{settings['DB_PASSWORD']}"
        f"@{settings['DB_HOST']}:{settings['DB_PORT']}/{settings['DB_NAME']}"
    )
    print(f"Connecting to {settings['DB_HOST']}:{settings['DB_PORT']}/{settings['DB_NAME']}")
    engine = create_engine(url)
    with engine.connect() as conn:
        df = pd.read_sql(text(EXTRACT_SQL), conn)
    print(f"Extracted {len(df)} payments")
    return df


def transform(df, report_month):
    if report_month:
        df = df[df["month"] == report_month]
        print(f"Kept {len(df)} payments for {report_month}")
    summary = (
        df.groupby(["month", "category"], as_index=False)
        .agg(revenue=("amount", "sum"), rentals=("payment_id", "count"))
    )
    summary = summary.assign(
        revenue=summary["revenue"].astype(float).round(2),
        avg_payment=(summary["revenue"].astype(float) / summary["rentals"]).round(2),
    )
    summary = summary.sort_values(["month", "revenue"], ascending=[True, False])
    return summary


def load(summary, settings):
    out_dir = Path(settings["OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    suffix = settings["REPORT_MONTH"] or "all_months"
    out_file = out_dir / f"category_revenue_{suffix}.csv"
    summary.to_csv(out_file, index=False)
    print(f"Wrote {len(summary)} rows to {out_file}")


def main():
    settings = get_settings()
    payments = extract(settings)
    summary = transform(payments, settings["REPORT_MONTH"])
    load(summary, settings)
    print("Pipeline finished")


if __name__ == "__main__":
    main()
