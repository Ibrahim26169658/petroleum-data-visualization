
"""Petroleum Data Visualization - Data Cleaning and Validation."""

import pandas as pd


REQUIRED_COLUMNS = [
    "date",
    "well_name",
    "oil_rate",
    "gas_rate",
    "water_rate",
    "flowing_pressure",
    "water_cut",
]

NUMERIC_COLUMNS = [
    "oil_rate",
    "gas_rate",
    "water_rate",
    "flowing_pressure",
    "water_cut",
]


def validate_columns(data):
    """Check that all required columns exist."""

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )


def clean_dataset(data):
    """Clean and validate petroleum production data."""

    if not isinstance(data, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    cleaned = data.copy()

    validate_columns(cleaned)

    # Convert dates to datetime.
    cleaned["date"] = pd.to_datetime(
        cleaned["date"],
        errors="coerce"
    )

    # Remove records with missing essential information.
    cleaned = cleaned.dropna(
        subset=["date", "well_name"]
    )

    cleaned["well_name"] = (
        cleaned["well_name"].astype(str).str.strip()
    )

    cleaned = cleaned[
        cleaned["well_name"] != ""
    ]

    # Convert numerical columns.
    for column in NUMERIC_COLUMNS:
        cleaned[column] = pd.to_numeric(
            cleaned[column],
            errors="coerce"
        )

    # Remove rows with invalid numerical values.
    cleaned = cleaned.dropna(
        subset=NUMERIC_COLUMNS
    )

    # Remove physically invalid negative values.
    non_negative_columns = [
        "oil_rate",
        "gas_rate",
        "water_rate",
    ]

    for column in non_negative_columns:
        cleaned = cleaned[
            cleaned[column] >= 0
        ]

    # Flowing pressure must be positive.
    cleaned = cleaned[
        cleaned["flowing_pressure"] > 0
    ]

    # Water cut must be between 0 and 100.
    cleaned = cleaned[
        cleaned["water_cut"].between(0, 100)
    ]

    # Remove duplicate well/date records.
    cleaned = cleaned.drop_duplicates(
        subset=["date", "well_name"],
        keep="last"
    )

    # Recalculate water cut from production rates.
    total_liquid = (
        cleaned["oil_rate"] + cleaned["water_rate"]
    )

    cleaned["water_cut"] = (
        cleaned["water_rate"]
        .div(total_liquid.where(total_liquid > 0))
        .mul(100)
        .fillna(0)
        .round(2)
    )

    # Sort records chronologically.
    cleaned = cleaned.sort_values(
        ["well_name", "date"]
    ).reset_index(drop=True)

    return cleaned


def generate_quality_report(original, cleaned):
    """Generate a basic data quality report."""

    return {
        "original_records": len(original),
        "cleaned_records": len(cleaned),
        "removed_records": len(original) - len(cleaned),
        "missing_values_after_cleaning": int(
            cleaned.isnull().sum().sum()
        ),
        "duplicate_records_after_cleaning": int(
            cleaned.duplicated(
                subset=["date", "well_name"]
            ).sum()
        ),
    }


if __name__ == "__main__":

    input_file = "data/raw/petroleum_production.csv"
    output_file = "data/processed/cleaned_production.csv"

    raw_data = pd.read_csv(input_file)

    cleaned_data = clean_dataset(raw_data)

    report = generate_quality_report(
        raw_data,
        cleaned_data
    )

    cleaned_data.to_csv(
        output_file,
        index=False
    )

    print("DATA CLEANING COMPLETED")
    print("-----------------------")

    for key, value in report.items():
        print(f"{key}: {value}")

    print("\nCLEANED DATA PREVIEW:")
    print(cleaned_data.head())
