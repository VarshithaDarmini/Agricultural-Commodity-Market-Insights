# ============================================================
# Agricultural Commodity Market Insights System
# Step 2: Exploratory Data Analysis (EDA)
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# ------------------------------------------------------------
# 1. Project paths
# ------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR
    / "data"
    / "processed"
    / "cleaned_market_prices.csv"
)

OUTPUT_DIR = BASE_DIR / "reports" / "eda"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ------------------------------------------------------------
# 2. Load cleaned dataset
# ------------------------------------------------------------

print("=" * 70)
print("AGRICULTURAL COMMODITY MARKET INSIGHTS SYSTEM")
print("EXPLORATORY DATA ANALYSIS")
print("=" * 70)

print("\n[1] Loading cleaned dataset...")

df = pd.read_csv(INPUT_FILE)

print("Dataset loaded successfully.")

print(f"Rows    : {len(df):,}")
print(f"Columns : {len(df.columns)}")


# ------------------------------------------------------------
# 3. Basic information
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[2] DATASET INFORMATION")
print("=" * 70)

print("\nColumns:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nFirst 5 records:")
print(df.head())


# ------------------------------------------------------------
# 4. Unique values
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[3] UNIQUE VALUE ANALYSIS")
print("=" * 70)

print(f"\nUnique States      : {df['State'].nunique()}")
print(f"Unique Districts   : {df['District'].nunique()}")
print(f"Unique Markets     : {df['Market'].nunique()}")
print(f"Unique Commodities : {df['Commodity'].nunique()}")
print(f"Unique Varieties   : {df['Variety'].nunique()}")
print(f"Unique Grades      : {df['Grade'].nunique()}")

print("\nCommodity categories:")
print(
    df["Commodity_Category"]
    .value_counts()
    .to_string()
)


# ------------------------------------------------------------
# 5. Commodity distribution
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[4] COMMODITY DISTRIBUTION")
print("=" * 70)

commodity_counts = (
    df["Commodity"]
    .value_counts()
)

print("\nTop 20 commodities by number of market records:")

print(
    commodity_counts
    .head(20)
    .to_string()
)


# ------------------------------------------------------------
# 6. State distribution
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[5] STATE DISTRIBUTION")
print("=" * 70)

state_counts = (
    df["State"]
    .value_counts()
)

print("\nTop 20 states by number of records:")

print(
    state_counts
    .head(20)
    .to_string()
)


# ------------------------------------------------------------
# 7. Price analysis
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[6] PRICE ANALYSIS")
print("=" * 70)

price_columns = [
    "Min_Price",
    "Max_Price",
    "Modal_Price"
]

print("\nOverall price statistics:")

print(
    df[price_columns]
    .describe()
    .round(2)
)


# ------------------------------------------------------------
# 8. Average price by commodity
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[7] AVERAGE PRICE BY COMMODITY")
print("=" * 70)

commodity_price = (
    df.groupby("Commodity")
    .agg(
        Average_Min_Price=("Min_Price", "mean"),
        Average_Max_Price=("Max_Price", "mean"),
        Average_Modal_Price=("Modal_Price", "mean"),
        Records=("Commodity", "count")
    )
    .sort_values(
        "Average_Modal_Price",
        ascending=False
    )
)

print(
    commodity_price
    .head(20)
    .round(2)
    .to_string()
)

commodity_price.to_csv(
    OUTPUT_DIR / "commodity_price_summary.csv"
)


# ------------------------------------------------------------
# 9. Average price by category
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[8] AVERAGE PRICE BY CATEGORY")
print("=" * 70)

category_price = (
    df.groupby("Commodity_Category")
    .agg(
        Average_Min_Price=("Min_Price", "mean"),
        Average_Max_Price=("Max_Price", "mean"),
        Average_Modal_Price=("Modal_Price", "mean"),
        Records=("Commodity_Category", "count")
    )
    .sort_values(
        "Average_Modal_Price",
        ascending=False
    )
)

print(
    category_price
    .round(2)
    .to_string()
)

category_price.to_csv(
    OUTPUT_DIR / "category_price_summary.csv"
)


# ------------------------------------------------------------
# 10. Average price by state
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[9] AVERAGE PRICE BY STATE")
print("=" * 70)

state_price = (
    df.groupby("State")
    .agg(
        Average_Min_Price=("Min_Price", "mean"),
        Average_Max_Price=("Max_Price", "mean"),
        Average_Modal_Price=("Modal_Price", "mean"),
        Records=("State", "count")
    )
    .sort_values(
        "Average_Modal_Price",
        ascending=False
    )
)

print(
    state_price
    .head(20)
    .round(2)
    .to_string()
)

state_price.to_csv(
    OUTPUT_DIR / "state_price_summary.csv"
)


# ------------------------------------------------------------
# 11. Price range analysis
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[10] PRICE RANGE ANALYSIS")
print("=" * 70)

price_range_summary = (
    df.groupby("Commodity")
    .agg(
        Average_Price_Range=("Price_Range", "mean"),
        Average_Range_Percentage=(
            "Price_Range_Percentage",
            "mean"
        )
    )
    .sort_values(
        "Average_Price_Range",
        ascending=False
    )
)

print(
    price_range_summary
    .head(20)
    .round(2)
    .to_string()
)

price_range_summary.to_csv(
    OUTPUT_DIR / "price_range_summary.csv"
)


# ------------------------------------------------------------
# 12. Market performance
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[11] MARKET PERFORMANCE")
print("=" * 70)

market_summary = (
    df.groupby("Market")
    .agg(
        Average_Modal_Price=("Modal_Price", "mean"),
        Minimum_Price=("Min_Price", "min"),
        Maximum_Price=("Max_Price", "max"),
        Commodity_Count=("Commodity", "nunique"),
        Record_Count=("Market", "count")
    )
    .sort_values(
        "Average_Modal_Price",
        ascending=False
    )
)

print(
    market_summary
    .head(20)
    .round(2)
    .to_string()
)

market_summary.to_csv(
    OUTPUT_DIR / "market_performance.csv"
)


# ------------------------------------------------------------
# 13. Grade analysis
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[12] GRADE ANALYSIS")
print("=" * 70)

grade_summary = (
    df.groupby("Grade")
    .agg(
        Average_Modal_Price=("Modal_Price", "mean"),
        Record_Count=("Grade", "count")
    )
    .sort_values(
        "Average_Modal_Price",
        ascending=False
    )
)

print(
    grade_summary
    .head(15)
    .round(2)
    .to_string()
)

grade_summary.to_csv(
    OUTPUT_DIR / "grade_price_summary.csv"
)


# ------------------------------------------------------------
# 14. Variety analysis
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[13] VARIETY ANALYSIS")
print("=" * 70)

variety_summary = (
    df.groupby("Variety")
    .agg(
        Average_Modal_Price=("Modal_Price", "mean"),
        Record_Count=("Variety", "count")
    )
    .sort_values(
        "Average_Modal_Price",
        ascending=False
    )
)

print("\nTop 20 varieties by average modal price:")

print(
    variety_summary
    .head(20)
    .round(2)
    .to_string()
)

variety_summary.to_csv(
    OUTPUT_DIR / "variety_price_summary.csv"
)


# ------------------------------------------------------------
# 15. Visualizations
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[14] CREATING VISUALIZATIONS")
print("=" * 70)


# ------------------------------------------------------------
# Chart 1: Top commodities
# ------------------------------------------------------------

top_commodities = (
    commodity_counts
    .head(15)
    .sort_values()
)

plt.figure(figsize=(10, 7))

top_commodities.plot(
    kind="barh"
)

plt.title(
    "Top 15 Commodities by Number of Market Records"
)

plt.xlabel("Number of Records")
plt.ylabel("Commodity")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "top_commodities.png",
    dpi=300
)

plt.close()


# ------------------------------------------------------------
# Chart 2: Average price by category
# ------------------------------------------------------------

category_chart = (
    category_price["Average_Modal_Price"]
    .sort_values()
)

plt.figure(figsize=(9, 6))

category_chart.plot(
    kind="barh"
)

plt.title(
    "Average Modal Price by Commodity Category"
)

plt.xlabel("Average Modal Price")
plt.ylabel("Category")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "average_price_by_category.png",
    dpi=300
)

plt.close()


# ------------------------------------------------------------
# Chart 3: Top states by average price
# ------------------------------------------------------------

top_states = (
    state_price["Average_Modal_Price"]
    .head(15)
    .sort_values()
)

plt.figure(figsize=(10, 7))

top_states.plot(
    kind="barh"
)

plt.title(
    "Top 15 States by Average Modal Price"
)

plt.xlabel("Average Modal Price")
plt.ylabel("State")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "average_price_by_state.png",
    dpi=300
)

plt.close()


# ------------------------------------------------------------
# Chart 4: Price distribution
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

df["Modal_Price"].plot(
    kind="hist",
    bins=50
)

plt.title(
    "Distribution of Modal Prices"
)

plt.xlabel("Modal Price")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "modal_price_distribution.png",
    dpi=300
)

plt.close()


# ------------------------------------------------------------
# 16. Save EDA summary
# ------------------------------------------------------------

summary_file = OUTPUT_DIR / "eda_summary.txt"

with open(summary_file, "w", encoding="utf-8") as file:

    file.write(
        "AGRICULTURAL COMMODITY MARKET INSIGHTS SYSTEM\n"
    )

    file.write(
        "EXPLORATORY DATA ANALYSIS SUMMARY\n\n"
    )

    file.write(
        f"Total records: {len(df):,}\n"
    )

    file.write(
        f"States: {df['State'].nunique()}\n"
    )

    file.write(
        f"Districts: {df['District'].nunique()}\n"
    )

    file.write(
        f"Markets: {df['Market'].nunique()}\n"
    )

    file.write(
        f"Commodities: {df['Commodity'].nunique()}\n"
    )

    file.write(
        f"Varieties: {df['Variety'].nunique()}\n"
    )

    file.write(
        f"Grades: {df['Grade'].nunique()}\n"
    )

    file.write(
        f"\nDate range: "
        f"{df['Arrival_Date'].min()} "
        f"to "
        f"{df['Arrival_Date'].max()}\n"
    )


print("\nEDA completed successfully.")

print("\nReports saved to:")

print(OUTPUT_DIR)

print("\nGenerated files include:")

print("  - commodity_price_summary.csv")
print("  - category_price_summary.csv")
print("  - state_price_summary.csv")
print("  - price_range_summary.csv")
print("  - market_performance.csv")
print("  - grade_price_summary.csv")
print("  - variety_price_summary.csv")
print("  - top_commodities.png")
print("  - average_price_by_category.png")
print("  - average_price_by_state.png")
print("  - modal_price_distribution.png")
print("  - eda_summary.txt")

print("\n" + "=" * 70)
print("EDA COMPLETED")
print("=" * 70)