# ============================================================
# Agricultural Commodity Market Insights System
# Step 1: Data Cleaning & Data Quality Analysis
# ============================================================

import pandas as pd
import numpy as np
from pathlib import Path


# ------------------------------------------------------------
# 1. Define project paths
# ------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_FILE = (
    BASE_DIR
    / "data"
    / "raw"
    / "agricultural_market_prices.csv"
)

PROCESSED_DIR = (
    BASE_DIR
    / "data"
    / "processed"
)

OUTPUT_FILE = (
    PROCESSED_DIR
    / "cleaned_market_prices.csv"
)

PROCESSED_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# ------------------------------------------------------------
# 2. Load raw dataset
# ------------------------------------------------------------

print("=" * 70)
print("AGRICULTURAL COMMODITY MARKET INSIGHTS SYSTEM")
print("DATA CLEANING & QUALITY ANALYSIS")
print("=" * 70)

print("\n[1] Loading raw dataset...")

try:

    df = pd.read_csv(RAW_FILE)

except FileNotFoundError:

    print("\nERROR: Dataset not found.")
    print(f"Expected location: {RAW_FILE}")

    raise SystemExit


print("Dataset loaded successfully.")


# ------------------------------------------------------------
# 3. Initial dataset inspection
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[2] INITIAL DATASET INFORMATION")
print("=" * 70)

print(
    f"\nNumber of rows    : "
    f"{df.shape[0]:,}"
)

print(
    f"Number of columns : "
    f"{df.shape[1]}"
)


print("\nColumn names:")

for column in df.columns:

    print(f"  - {column}")


print("\nFirst 5 records:")

print(df.head())


# ------------------------------------------------------------
# 4. Clean column names
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[3] CLEANING COLUMN NAMES")
print("=" * 70)


# Convert:
# Min_x0020_Price   -> Min_Price
# Max_x0020_Price   -> Max_Price
# Modal_x0020_Price -> Modal_Price

df.columns = (
    df.columns
    .str.strip()
    .str.replace(
        "_x0020_",
        "_",
        regex=False
    )
    .str.replace(
        " ",
        "_",
        regex=False
    )
)


print("\nCleaned column names:")

for column in df.columns:

    print(f"  - {column}")


# ------------------------------------------------------------
# 5. Standardize text columns
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[4] STANDARDIZING TEXT DATA")
print("=" * 70)


text_columns = [
    "State",
    "District",
    "Market",
    "Commodity",
    "Variety",
    "Grade"
]


for column in text_columns:

    if column in df.columns:

        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
        )


print(
    "Text fields standardized successfully."
)


# ------------------------------------------------------------
# 6. Convert date column
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[5] CONVERTING DATE DATA")
print("=" * 70)


df["Arrival_Date"] = pd.to_datetime(
    df["Arrival_Date"],
    errors="coerce",
    dayfirst=True
)


invalid_dates = (
    df["Arrival_Date"]
    .isna()
    .sum()
)


print(
    f"Invalid/missing dates: "
    f"{invalid_dates:,}"
)


# ------------------------------------------------------------
# 7. Convert price columns to numeric
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[6] CONVERTING PRICE COLUMNS")
print("=" * 70)


price_columns = [
    "Min_Price",
    "Max_Price",
    "Modal_Price"
]


for column in price_columns:

    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )


print(
    "Price columns converted to numeric format."
)


print("\nPrice data types:")

print(
    df[price_columns]
    .dtypes
)


# ------------------------------------------------------------
# 8. Missing-value analysis
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[7] MISSING VALUE ANALYSIS")
print("=" * 70)


missing_values = (
    df.isnull()
    .sum()
)


missing_table = pd.DataFrame({

    "Column":
        missing_values.index,

    "Missing_Values":
        missing_values.values,

    "Missing_Percentage":
        (
            missing_values.values
            / len(df)
            * 100
        ).round(2)

})


missing_table = missing_table[
    missing_table["Missing_Values"] > 0
]


if missing_table.empty:

    print(
        "\nNo missing values found."
    )

else:

    print(
        "\nMissing-value summary:"
    )

    print(
        missing_table
        .to_string(index=False)
    )


# ------------------------------------------------------------
# 9. Duplicate analysis
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[8] DUPLICATE RECORD ANALYSIS")
print("=" * 70)


duplicate_count = (
    df.duplicated()
    .sum()
)


print(
    f"Duplicate records found: "
    f"{duplicate_count:,}"
)


if duplicate_count > 0:

    df = (
        df
        .drop_duplicates()
        .copy()
    )

    print(
        f"Removed "
        f"{duplicate_count:,} "
        f"duplicate records."
    )

else:

    print(
        "No duplicate records were removed."
    )


# ------------------------------------------------------------
# 10. Validate price values
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[9] PRICE VALIDATION")
print("=" * 70)


# Negative prices

negative_price_mask = (

    (df["Min_Price"] < 0)

    |

    (df["Max_Price"] < 0)

    |

    (df["Modal_Price"] < 0)

)


negative_prices = (
    negative_price_mask.sum()
)


print(
    f"Records containing negative prices: "
    f"{negative_prices:,}"
)


# Check logical price order

invalid_price_order = (

    (df["Min_Price"] > df["Max_Price"])

    |

    (df["Modal_Price"] < df["Min_Price"])

    |

    (df["Modal_Price"] > df["Max_Price"])

)


invalid_price_order_count = (
    invalid_price_order.sum()
)


print(
    "Records with inconsistent price ranges: "
    f"{invalid_price_order_count:,}"
)


# Remove negative-price records

if negative_prices > 0:

    df = (
        df
        .loc[~negative_price_mask]
        .copy()
    )

    print(
        "Negative-price records removed."
    )

else:

    print(
        "No negative-price records found."
    )


# ------------------------------------------------------------
# 11. Create price-related analytical features
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[10] CREATING ANALYTICAL FEATURES")
print("=" * 70)


df["Price_Range"] = (
    df["Max_Price"]
    - df["Min_Price"]
)


df["Price_Range_Percentage"] = np.where(

    df["Min_Price"] > 0,

    (
        df["Price_Range"]
        /
        df["Min_Price"]
    )
    * 100,

    np.nan

)


print("Created:")

print("  - Price_Range")

print("  - Price_Range_Percentage")


# ------------------------------------------------------------
# 12. Create time-related features
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[11] CREATING TIME FEATURES")
print("=" * 70)


df["Year"] = (
    df["Arrival_Date"]
    .dt.year
)

df["Month"] = (
    df["Arrival_Date"]
    .dt.month
)

df["Month_Name"] = (
    df["Arrival_Date"]
    .dt.month_name()
)

df["Quarter"] = (
    df["Arrival_Date"]
    .dt.quarter
)

df["Day"] = (
    df["Arrival_Date"]
    .dt.day
)

df["Day_Name"] = (
    df["Arrival_Date"]
    .dt.day_name()
)


print("\nCreated time features:")

print("  - Year")
print("  - Month")
print("  - Month_Name")
print("  - Quarter")
print("  - Day")
print("  - Day_Name")


# ------------------------------------------------------------
# 13. Improved commodity categorization
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[12] CREATING IMPROVED COMMODITY CATEGORIES")
print("=" * 70)


def classify_commodity(commodity):

    if pd.isna(commodity):

        return "Unknown"


    name = (
        str(commodity)
        .strip()
        .lower()
    )


    # ========================================================
    # VEGETABLES
    # ========================================================

    vegetable_keywords = [

        "tomato",
        "onion",
        "potato",
        "brinjal",
        "eggplant",

        "cabbage",
        "cauliflower",
        "carrot",
        "radish",
        "turnip",
        "beetroot",

        "bhindi",
        "ladies finger",
        "lady finger",
        "okra",

        "capsicum",
        "bell pepper",

        "chilli",
        "chilly",
        "green chilli",
        "green chilly",

        "cucumber",
        "cucumbar",
        "kheera",

        "bottle gourd",
        "bottlegourd",
        "lauki",

        "bitter gourd",
        "bitterguard",
        "karela",

        "ridge gourd",
        "ridgeguard",
        "tori",

        "snake gourd",
        "snakeguard",

        "ash gourd",
        "ashgourd",

        "pumpkin",

        "drumstick",
        "moringa",

        "peas",
        "green peas",

        "beans",
        "french beans",
        "cluster beans",

        "spinach",
        "palak",

        "amaranthus",

        "sweet potato",

        "tapioca",
        "cassava",

        "yam",

        "mushroom",
        "mashroom",

        "garlic"

    ]


    # ========================================================
    # FRUITS
    # ========================================================

    fruit_keywords = [

        "apple",
        "banana",
        "banana - green",
        "green banana",

        "mango",

        "orange",
        "mandarin",

        "papaya",

        "pomegranate",

        "guava",

        "grapes",

        "watermelon",

        "pineapple",

        "lemon",
        "lime",

        "pear",

        "peach",

        "plum",

        "sapota",
        "chikoo",

        "jackfruit",

        "custard apple",

        "kiwi",

        "coconut",

        "muskmelon",

        "dragon fruit"


    ]


    # ========================================================
    # CEREALS
    # ========================================================

    cereal_keywords = [

        "rice",
        "paddy",

        "wheat",

        "maize",
        "corn",

        "bajra",

        "jowar",
        "sorghum",

        "barley",

        "ragi",

        "millet",

        "foxtail millet",

        "little millet",

        "pearl millet"


    ]


    # ========================================================
    # PULSES
    # ========================================================

    pulse_keywords = [

        "chickpea",
        "chick peas",

        "chana",

        "gram",

        "kabuli",

        "lentil",

        "masur",

        "pigeon pea",
        "pigeonpea",

        "arhar",

        "tur",

        "moong",

        "green gram",

        "mung",

        "urad",

        "black gram",

        "cowpea",

        "lobia",

        "horse gram",

        "rajma",

        "kidney bean",

        "field pea",

        "dal"


    ]


    # ========================================================
    # SPICES
    # ========================================================

    spice_keywords = [

        "turmeric",

        "cumin",
        "jeera",

        "coriander",

        "pepper",
        "black pepper",

        "cardamom",

        "ginger",

        "garlic",

        "fenugreek",
        "methi",

        "clove",

        "nutmeg",

        "cinnamon",

        "mustard",

        "fennel",

        "ajwain",

        "asafoetida",

        "saffron",

        "tamarind"


    ]


    # ========================================================
    # CLASSIFICATION
    # ========================================================

    if any(
        keyword in name
        for keyword in vegetable_keywords
    ):

        return "Vegetables"


    if any(
        keyword in name
        for keyword in fruit_keywords
    ):

        return "Fruits"


    if any(
        keyword in name
        for keyword in cereal_keywords
    ):

        return "Cereals"


    if any(
        keyword in name
        for keyword in pulse_keywords
    ):

        return "Pulses"


    if any(
        keyword in name
        for keyword in spice_keywords
    ):

        return "Spices"


    return "Other"


# Apply classification

df["Commodity_Category"] = (
    df["Commodity"]
    .apply(classify_commodity)
)


# ------------------------------------------------------------
# 14. Category distribution
# ------------------------------------------------------------

print("\nCommodity categories created.")


category_counts = (
    df["Commodity_Category"]
    .value_counts()
)


print("\nCategory distribution:")

print(
    category_counts
    .to_string()
)


# ------------------------------------------------------------
# 15. Category percentages
# ------------------------------------------------------------

print("\nCategory percentages:")


category_percentages = (

    df["Commodity_Category"]
    .value_counts(
        normalize=True
    )
    .mul(100)
    .round(2)

)


print(
    category_percentages
    .to_string()
)


# ------------------------------------------------------------
# 16. Show commodities classified as Other
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[13] REVIEWING UNCLASSIFIED COMMODITIES")
print("=" * 70)


other_commodities = (

    df.loc[
        df["Commodity_Category"] == "Other",
        "Commodity"
    ]

    .value_counts()

)


print(
    f"\nNumber of different commodities "
    f"still classified as Other: "
    f"{len(other_commodities):,}"
)


print(
    "\nTop 30 Other commodities:"
)


print(
    other_commodities
    .head(30)
    .to_string()
)


# ------------------------------------------------------------
# 17. Final data quality report
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[14] FINAL DATA QUALITY REPORT")
print("=" * 70)


print(
    f"\nFinal number of records: "
    f"{len(df):,}"
)


print(
    "\nMissing values after cleaning:"
)


final_missing = (
    df.isnull()
    .sum()
)


final_missing_table = pd.DataFrame({

    "Column":
        final_missing.index,

    "Missing_Values":
        final_missing.values,

    "Missing_Percentage":
        (
            final_missing.values
            / len(df)
            * 100
        ).round(2)

})


print(
    final_missing_table
    .to_string(index=False)
)


# ------------------------------------------------------------
# 18. Dataset summary
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[15] DATASET SUMMARY")
print("=" * 70)


print("\nNumber of states:")

print(
    df["State"]
    .nunique()
)


print("\nNumber of districts:")

print(
    df["District"]
    .nunique()
)


print("\nNumber of markets:")

print(
    df["Market"]
    .nunique()
)


print("\nNumber of commodities:")

print(
    df["Commodity"]
    .nunique()
)


print("\nNumber of varieties:")

print(
    df["Variety"]
    .nunique()
)


print("\nNumber of grades:")

print(
    df["Grade"]
    .nunique()
)


print("\nDate range:")


if df["Arrival_Date"].notna().any():

    print(
        f"{df['Arrival_Date'].min().date()} "
        f"to "
        f"{df['Arrival_Date'].max().date()}"
    )


# ------------------------------------------------------------
# 19. Price statistics
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[16] PRICE STATISTICS")
print("=" * 70)


price_summary = (

    df[
        [
            "Min_Price",
            "Max_Price",
            "Modal_Price"
        ]
    ]

    .describe()

    .round(2)

)


print(
    price_summary
)


# ------------------------------------------------------------
# 20. Save cleaned dataset
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("[17] SAVING CLEANED DATASET")
print("=" * 70)


df.to_csv(
    OUTPUT_FILE,
    index=False
)


print(
    "\nCleaned dataset saved successfully!"
)


print(
    "\nOutput file:"
)


print(
    OUTPUT_FILE
)


print("\n" + "=" * 70)
print("DATA CLEANING COMPLETED SUCCESSFULLY")
print("=" * 70)