import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from src.dataset_generator import (
    generate_dataset,
    save_dataset,
    WELL_NAMES,
    MIN_FLOWING_PRESSURE_PSI,
)


class TestDatasetGenerator(unittest.TestCase):

    def test_default_dataset_has_150_records(self):
        df = generate_dataset()
        self.assertEqual(len(df), 150)

    def test_dataset_has_five_wells(self):
        df = generate_dataset()
        self.assertEqual(df["well_name"].nunique(), 5)

    def test_each_well_has_30_records(self):
        df = generate_dataset()
        counts = df["well_name"].value_counts()

        for well in WELL_NAMES:
            self.assertEqual(counts[well], 30)

    def test_dataset_has_seven_columns(self):
        df = generate_dataset()
        self.assertEqual(len(df.columns), 7)

    def test_no_missing_values(self):
        df = generate_dataset()
        self.assertFalse(df.isnull().any().any())

    def test_production_rates_are_non_negative(self):
        df = generate_dataset()
        columns = ["oil_rate", "gas_rate", "water_rate"]

        for column in columns:
            self.assertTrue((df[column] >= 0).all())

    def test_water_cut_is_between_zero_and_100(self):
        df = generate_dataset()
        self.assertTrue(
            ((df["water_cut"] >= 0) &
             (df["water_cut"] <= 100)).all()
        )

    def test_same_seed_produces_same_data(self):
        df1 = generate_dataset(seed=42)
        df2 = generate_dataset(seed=42)
        self.assertTrue(df1.equals(df2))

    def test_custom_days(self):
        df = generate_dataset(days=10)
        self.assertEqual(len(df), 50)

    def test_zero_days_rejected(self):
        with self.assertRaises(ValueError):
            generate_dataset(days=0)

    def test_negative_days_rejected(self):
        with self.assertRaises(ValueError):
            generate_dataset(days=-5)

    def test_boolean_days_rejected(self):
        with self.assertRaises(TypeError):
            generate_dataset(days=True)

    def test_non_integer_days_rejected(self):
        for value in [2.5, "10"]:
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    generate_dataset(days=value)

    def test_boolean_seed_rejected(self):
        with self.assertRaises(TypeError):
            generate_dataset(seed=True)

    def test_non_integer_seed_rejected(self):
        for value in [2.5, "42"]:
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    generate_dataset(seed=value)

    def test_negative_seed_rejected(self):
        with self.assertRaises(ValueError):
            generate_dataset(seed=-1)

    def test_invalid_start_date_rejected(self):
        with self.assertRaises(ValueError):
            generate_dataset(start_date="not-a-date")

    def test_empty_start_date_rejected(self):
        with self.assertRaises(ValueError):
            generate_dataset(start_date="")

    def test_custom_start_date_and_days(self):
        df = generate_dataset(
            start_date="2026-03-01",
            days=5
        )
        expected_dates = pd.date_range(
            "2026-03-01",
            periods=5,
            freq="D"
        )
        actual_dates = pd.DatetimeIndex(df["date"].unique())

        self.assertEqual(
            list(actual_dates),
            list(expected_dates)
        )

    def test_pressure_respects_synthetic_boundary(self):
        df = generate_dataset(days=1000)

        self.assertTrue(
            (df["flowing_pressure"] >=
             MIN_FLOWING_PRESSURE_PSI).all()
        )

    def test_pressure_values_are_finite(self):
        df = generate_dataset(days=1000)

        self.assertTrue(
            np.isfinite(df["flowing_pressure"]).all()
        )

    def test_water_cut_matches_formula(self):
        df = generate_dataset()

        total_liquid = df["oil_rate"] + df["water_rate"]
        expected = (
            df["water_rate"] / total_liquid * 100
        )

        np.testing.assert_allclose(
            df["water_cut"],
            expected.round(2),
            atol=0.01
        )

    def test_save_dataset_creates_parent_and_csv(self):
        df = generate_dataset(days=2)

        with tempfile.TemporaryDirectory() as temp_dir:
            output = (
                Path(temp_dir) /
                "new_folder" /
                "production.csv"
            )

            saved_path = save_dataset(df, output)
            loaded = pd.read_csv(saved_path)

            self.assertTrue(saved_path.exists())
            self.assertEqual(len(loaded), 10)
            self.assertEqual(len(loaded.columns), 7)

    def test_save_dataset_rejects_non_dataframe(self):
        with self.assertRaises(TypeError):
            save_dataset([1, 2, 3], "test.csv")


if __name__ == "__main__":
    unittest.main()
