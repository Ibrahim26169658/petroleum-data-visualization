
"""Petroleum Data Visualization - Production Charts."""

from pathlib import Path

import matplotlib.pyplot as plt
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

NUMERIC_COLUMNS = [
    "oil_rate",
    "gas_rate",
    "water_rate",
    "flowing_pressure",
    "water_cut",
]


def validate_visualization_data(data):
    """Validate production data before visualization."""

    if not isinstance(data, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    missing = [
        column for column in REQUIRED_COLUMNS
        if column not in data.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    if data.empty:
        raise ValueError("Dataset cannot be empty.")

    if data["well_name"].isna().any():
        raise ValueError("Well names cannot be missing.")

    well_names = data["well_name"].astype("string").str.strip()

    if well_names.eq("").any():
        raise ValueError("Well names cannot be blank.")

    parsed_dates = pd.to_datetime(
        data["date"],
        errors="coerce",
        format="mixed"
    )

    if parsed_dates.isna().any():
        raise ValueError("Dates contain missing or invalid values.")

    duplicate_mask = pd.DataFrame({
        "well_name": well_names,
        "date": parsed_dates
    }).duplicated()

    if duplicate_mask.any():
        raise ValueError(
            "Duplicate well/date records are not allowed."
        )

    for column in NUMERIC_COLUMNS:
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

    production_columns = [
        "oil_rate", "gas_rate", "water_rate"
    ]

    if (data[production_columns] < 0).any().any():
        raise ValueError("Production rates cannot be negative.")

    if (data["flowing_pressure"] <= 0).any():
        raise ValueError("Flowing pressure must be positive.")

    if ((data["water_cut"] < 0) |
            (data["water_cut"] > 100)).any():
        raise ValueError("Water cut must be between 0 and 100.")

    return True


def prepare_data(data):
    """Validate and prepare data for plotting."""

    validate_visualization_data(data)

    prepared = data.copy()

    prepared["date"] = pd.to_datetime(
        prepared["date"],
        errors="raise"
    )

    return prepared.sort_values(
        ["well_name", "date"]
    ).reset_index(drop=True)


def plot_production_trend(data, column, title, ylabel, output_path):
    """Plot daily production trends for all wells."""

    fig, ax = plt.subplots(figsize=(11, 6))

    for well, group in data.groupby("well_name"):
        ax.plot(
            group["date"],
            group[column],
            marker="o",
            markersize=3,
            linewidth=1.8,
            label=well
        )

    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.set_xlabel("Date")
    ax.set_ylabel(ylabel)
    ax.grid(True, alpha=0.3)
    ax.legend(title="Well", loc="best")

    fig.autofmt_xdate()
    fig.tight_layout()

    fig.savefig(
        output_path,
        dpi=200,
        bbox_inches="tight"
    )

    plt.close(fig)

    return output_path


def plot_cumulative_oil(data, output_path):
    """Plot cumulative oil production for each well."""

    prepared = data.copy()

    prepared["cumulative_oil"] = (
        prepared.groupby("well_name")["oil_rate"].cumsum()
    )

    fig, ax = plt.subplots(figsize=(11, 6))

    for well, group in prepared.groupby("well_name"):
        ax.plot(
            group["date"],
            group["cumulative_oil"],
            linewidth=2,
            label=well
        )

    ax.set_title(
        "Cumulative Oil Production",
        fontsize=14,
        fontweight="bold"
    )
    ax.set_xlabel("Date")
    ax.set_ylabel("Cumulative Oil (STB)")
    ax.grid(True, alpha=0.3)
    ax.legend(title="Well")

    fig.autofmt_xdate()
    fig.tight_layout()

    fig.savefig(
        output_path,
        dpi=200,
        bbox_inches="tight"
    )

    plt.close(fig)

    return output_path


def plot_average_oil_rate(data, output_path):
    """Compare average daily oil production between wells."""

    averages = (
        data.groupby("well_name")["oil_rate"]
        .mean()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots(figsize=(10, 6))

    bars = ax.bar(
        averages.index,
        averages.values
    )

    ax.bar_label(
        bars,
        fmt="%.1f",
        padding=3
    )

    ax.set_title(
        "Average Oil Production Rate by Well",
        fontsize=14,
        fontweight="bold"
    )
    ax.set_xlabel("Well")
    ax.set_ylabel("Average Oil Rate (STB/day)")
    ax.grid(axis="y", alpha=0.3)

    fig.tight_layout()

    fig.savefig(
        output_path,
        dpi=200,
        bbox_inches="tight"
    )

    plt.close(fig)

    return output_path


def create_visualizations(
    data,
    output_dir="reports/figures"
):
    """Generate and save all six production charts."""

    prepared = prepare_data(data)

    output_dir = Path(output_dir)
    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    charts = []

    charts.append(
        plot_production_trend(
            prepared,
            "oil_rate",
            "Daily Oil Production Trends",
            "Oil Rate (STB/day)",
            output_dir / "oil_production_trend.png"
        )
    )

    charts.append(
        plot_production_trend(
            prepared,
            "gas_rate",
            "Daily Gas Production Trends",
            "Gas Rate (MSCF/day)",
            output_dir / "gas_production_trend.png"
        )
    )

    charts.append(
        plot_production_trend(
            prepared,
            "water_rate",
            "Daily Water Production Trends",
            "Water Rate (STB/day)",
            output_dir / "water_production_trend.png"
        )
    )

    charts.append(
        plot_cumulative_oil(
            prepared,
            output_dir / "cumulative_oil_production.png"
        )
    )

    charts.append(
        plot_production_trend(
            prepared,
            "water_cut",
            "Daily Water Cut Trends",
            "Water Cut (%)",
            output_dir / "water_cut_trend.png"
        )
    )

    charts.append(
        plot_average_oil_rate(
            prepared,
            output_dir / "average_oil_rate_comparison.png"
        )
    )

    return charts


if __name__ == "__main__":

    input_file = Path(
        "data/processed/cleaned_production.csv"
    )

    production_data = pd.read_csv(input_file)

    generated_charts = create_visualizations(
        production_data
    )

    print("PRODUCTION VISUALIZATION COMPLETED")
    print("----------------------------------")
    print("Total charts generated:", len(generated_charts))

    for chart in generated_charts:
        print("Saved:", chart)
