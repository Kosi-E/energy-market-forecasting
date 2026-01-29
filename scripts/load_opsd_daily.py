import os
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

CSV_PATH = "data/raw/time_series_60min_singleindex.csv"

# Start with Germany (DE). We can add more countries later.
PRICE_COL = "DE_LU_price_day_ahead"
LOAD_COL  = "DE_LU_load_actual_entsoe_transparency"
COUNTRY = "DE_LU"

db_url = (
    f"postgresql+psycopg2://{os.getenv('DB_USER')}:"
    f"{os.getenv('DB_PASSWORD')}@"
    f"{os.getenv('DB_HOST')}:"
    f"{os.getenv('DB_PORT')}/"
    f"{os.getenv('DB_NAME')}"
)

engine = create_engine(db_url)

print("Reading CSV (this can take a bit)...")
df = pd.read_csv(
    CSV_PATH,
    usecols=["cet_cest_timestamp", PRICE_COL, LOAD_COL],
)

# Force timestamp parsing as UTC to handle CET/CEST correctly
df["cet_cest_timestamp"] = pd.to_datetime(
    df["cet_cest_timestamp"],
    utc=True,
    errors="coerce",
)

# Drop rows where timestamp failed to parse
df = df.dropna(subset=["cet_cest_timestamp", PRICE_COL, LOAD_COL])

# Extract date safely
df["date"] = df["cet_cest_timestamp"].dt.date


# Convert hourly → daily
daily = (
    df.groupby("date", as_index=False)
      .agg(
          price_eur_mwh=(PRICE_COL, "mean"),   # avg hourly price
          demand_mwh=(LOAD_COL, "sum"),        # MW per hour summed ≈ MWh/day
      )
)
daily["country"] = COUNTRY

print(f"Daily rows ready: {len(daily):,}")

# Load into Postgres (replace existing DE rows while learning)
with engine.begin() as conn:
    conn.execute(text("DELETE FROM prices_daily WHERE country = :c"), {"c": COUNTRY})
    conn.execute(text("DELETE FROM demand_daily WHERE country = :c"), {"c": COUNTRY})

daily[["date", "country", "price_eur_mwh"]].to_sql(
    "prices_daily", engine, if_exists="append", index=False
)
daily[["date", "country", "demand_mwh"]].to_sql(
    "demand_daily", engine, if_exists="append", index=False
)

print("✅ Loaded into prices_daily and demand_daily")
print(daily.head())