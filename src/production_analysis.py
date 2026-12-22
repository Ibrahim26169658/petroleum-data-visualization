
"""Petroleum Data Visualization - Production Analysis."""

import numpy as np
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


def validate_analysis_data(data):
    """Validate input data before production analysis."""

    if not isinstance(data, pd.DataFrame):
        raise TypeError(
            "Input must be a pandas DataFrame."
        )

    missing = [
        column for column in REQUIRED_COLUMNS
        if column not in data.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    if data.empty:
        raise ValueError(
            "Input dataset cannot be empty."
        )

    # Validate well names.
    if data["well_name"].isna().any():
        raise ValueError("Well names cannot be missing.")

    well_names = data["well_name"].astype("string").str.strip()

    if well_names.eq("").any():
        raise ValueError("Well names cannot be blank.")

    # Validate dates without modifying the original DataFrame.
    parsed_dates = pd.to_datetime(
        data["date"],
        errors="coerce",
        format="mixed"
    )

    if parsed_dates.isna().any():
        raise ValueError("Dates contain missing or invalid values.")

    # Each well must have no more than one record per date.
    duplicate_mask = pd.DataFrame({
        "well_name": well_names,
        "date": parsed_dates
    }).duplicated()

    if duplicate_mask.any():
        raise ValueError(
            "Duplicate well/date records are not allowed."
        )

    numeric_columns = [
        "oil_rate",
        "gas_rate",
        "water_rate",
        "flowing_pressure",
        "water_cut",
    ]

    for column in numeric_columns:
        if not pd.api.types.is_numeric_dtype(data[column]):
            raise TypeError(
                f"{column} must contain numeric values."
            )

        if data[column].isna().any():
            raise ValueError(
                f"{column} contains missing values."
            )

        if not np.isfinite(data[column]).all():
            raise ValueError(
                f"{column} contains non-finite values."
            )

    if (data[["oil_rate", "gas_rate", "water_rate"]] < 0).any().any():
        raise ValueError(
            "Production rates cannot be negative."
        )

    if (data["flowing_pressure"] <= 0).any():
        raise ValueError(
            "Flowing pressure must be positive."
        )

    if ((data["water_cut"] < 0) | (data["water_cut"] > 100)).any():
        raise ValueError(
            "Water cut must be between 0 and 100."
        )

    return True


def analyze_well_performance(data):
    """Calculate production performance for each well."""

    validate_analysis_data(data)

    results = []

    for well, group in data.groupby("well_name"):

        group = group.sort_values("date")

        total_oil = group["oil_rate"].sum()
        total_gas = group["gas_rate"].sum()
        total_water = group["water_rate"].sum()

        total_liquid = total_oil + total_water

        average_oil = group["oil_rate"].mean()
        average_gas = group["gas_rate"].mean()
        average_water = group["water_rate"].mean()

        gor = (
            total_gas / total_oil
            if total_oil > 0 else 0
        )

        water_cut = (
            total_water / total_liquid * 100
            if total_liquid > 0 else 0
        )

        results.append({
            "well_name": well,
            "total_oil": round(total_oil, 2),
            "total_gas": round(total_gas, 2),
            "total_water": round(total_water, 2),
            "average_oil_rate": round(average_oil, 2),
            "average_gas_rate": round(average_gas, 2),
            "average_water_rate": round(average_water, 2),
            "gor": round(gor, 2),
            "water_cut": round(water_cut, 2),
            "average_flowing_pressure": round(
                group["flowing_pressure"].mean(), 2
            ),
            "production_days": len(group),
        })

    return pd.DataFrame(results)


def calculate_cumulative_oil(data):
    """Calculate cumulative oil production for each well."""

    validate_analysis_data(data)

    result = data.copy()

    result["date"] = pd.to_datetime(
        result["date"],
        errors="raise"
    )

    result = result.sort_values(
        ["well_name", "date"]
    ).reset_index(drop=True)

    result["cumulative_oil"] = (
        result.groupby("well_name")["oil_rate"].cumsum()
    )

    return result


if __name__ == "__main__":

    input_file = "data/processed/cleaned_production.csv"

    output_file = "data/processed/well_performance_summary.csv"

    cumulative_file = "data/processed/cumulative_oil_production.csv"

    from pathlib import Path

    Path(output_file).parent.mkdir(parents=True, exist_ok=True)
    Path(cumulative_file).parent.mkdir(parents=True, exist_ok=True)

    production_data = pd.read_csv(input_file)

    performance = analyze_well_performance(
        production_data
    )

    cumulative = calculate_cumulative_oil(
        production_data
    )

    performance.to_csv(
        output_file,
        index=False
    )

    cumulative.to_csv(
        cumulative_file,
        index=False
    )

    print("PRODUCTION ANALYSIS COMPLETED")
    print("-----------------------------")

    print("\nWELL PERFORMANCE SUMMARY:")
    print(performance.to_string(index=False))

    print("\nCUMULATIVE OIL PREVIEW:")
    print(
        cumulative[
            ["date", "well_name", "oil_rate", "cumulative_oil"]
        ].head(10).to_string(index=False)
    )

    print("\nSaved performance summary:", output_file)
    print("Saved cumulative production:", cumulative_file)
