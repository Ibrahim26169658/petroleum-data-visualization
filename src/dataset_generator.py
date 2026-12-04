
"""Petroleum Data Visualization - Dataset Generator."""

from pathlib import Path

import numpy as np
import pandas as pd

WELL_NAMES = [
    "TAURA-01",
    "TAURA-02",
    "KANO-01",
    "KANO-02",
    "BUK-01",
]


def generate_dataset(start_date="2026-01-01", days=30, seed=42):
    """Generate simulated daily production records."""

    if isinstance(days, bool) or not isinstance(days, int):
        raise TypeError("Days must be an integer.")

    if days <= 0:
        raise ValueError("Days must be greater than zero.")

    if isinstance(seed, bool) or not isinstance(seed, int):
        raise TypeError("Seed must be an integer.")

    rng = np.random.default_rng(seed)
    dates = pd.date_range(start=start_date, periods=days, freq="D")

    records = []

    for index, well in enumerate(WELL_NAMES):
        initial_oil = 850 - index * 90
        initial_gas = 1200 - index * 100
        initial_water = 150 + index * 20
        initial_pressure = 1800 - index * 100

        for day, date in enumerate(dates):
            oil = initial_oil * (1 - 0.002 * day) + rng.normal(0, 5)
            gas = initial_gas * (1 - 0.001 * day) + rng.normal(0, 10)
            water = initial_water * (1 + 0.003 * day) + rng.normal(0, 3)
            pressure = initial_pressure - 2 * day + rng.normal(0, 8)

            oil = max(0, oil)
            gas = max(0, gas)
            water = max(0, water)

            total_liquid = oil + water
            water_cut = (
                water / total_liquid * 100
                if total_liquid > 0 else 0
            )

            records.append({
                "date": date,
                "well_name": well,
                "oil_rate": round(oil, 2),
                "gas_rate": round(gas, 2),
                "water_rate": round(water, 2),
                "flowing_pressure": round(pressure, 2),
                "water_cut": round(water_cut, 2),
            })

    return pd.DataFrame(records)


def save_dataset(data, output_path):
    """Save production data to CSV."""

    if not isinstance(data, pd.DataFrame):
        raise TypeError("Data must be a pandas DataFrame.")

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(output_path, index=False)

    return output_path


if __name__ == "__main__":
    dataset = generate_dataset()

    output = save_dataset(
        dataset,
        "data/raw/petroleum_production.csv"
    )

    print("DATASET GENERATED SUCCESSFULLY")
    print("Total records:", len(dataset))
    print("Total wells:", dataset["well_name"].nunique())
    print("Total columns:", len(dataset.columns))
    print("Saved to:", output)
    print(dataset.head())
