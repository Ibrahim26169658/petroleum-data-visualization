
import unittest
import tempfile
from pathlib import Path

import pandas as pd

from src.visualization import (
    validate_visualization_data,
    prepare_data,
    create_visualizations,
)


class TestVisualization(unittest.TestCase):

    def setUp(self):
        self.data = pd.DataFrame({
            "date": [
                "2026-01-02",
                "2026-01-01",
                "2026-01-02",
                "2026-01-01",
            ],
            "well_name": [
                "TAURA-01",
                "TAURA-01",
                "KANO-01",
                "KANO-01",
            ],
            "oil_rate": [700, 800, 500, 600],
            "gas_rate": [1100, 1200, 800, 900],
            "water_rate": [300, 200, 500, 400],
            "flowing_pressure": [1700, 1800, 1500, 1600],
            "water_cut": [30, 20, 50, 40],
        })

    def test_valid_data_accepted(self):
        self.assertTrue(
            validate_visualization_data(self.data)
        )

    def test_non_dataframe_rejected(self):
        with self.assertRaises(TypeError):
            validate_visualization_data([1, 2, 3])

    def test_missing_column_rejected(self):
        invalid = self.data.drop(
            columns=["oil_rate"]
        )

        with self.assertRaises(ValueError):
            validate_visualization_data(invalid)

    def test_empty_dataset_rejected(self):
        empty = self.data.iloc[0:0].copy()

        with self.assertRaises(ValueError):
            validate_visualization_data(empty)

    def test_missing_numeric_value_rejected(self):
        invalid = self.data.copy()
        invalid.loc[0, "oil_rate"] = None

        with self.assertRaises(ValueError):
            validate_visualization_data(invalid)

    def test_nonnumeric_value_rejected(self):
        invalid = self.data.copy()
        invalid["oil_rate"] = invalid["oil_rate"].astype(object)
        invalid.loc[0, "oil_rate"] = "invalid"

        with self.assertRaises(TypeError):
            validate_visualization_data(invalid)

    def test_missing_well_name_rejected(self):
        invalid = self.data.copy()
        invalid.loc[0, "well_name"] = None

        with self.assertRaises(ValueError):
            validate_visualization_data(invalid)

    def test_data_sorted_by_well_and_date(self):
        result = prepare_data(self.data)

        taura = result[
            result["well_name"] == "TAURA-01"
        ]

        self.assertEqual(
            taura["oil_rate"].tolist(),
            [800, 700]
        )

    def test_prepare_data_does_not_change_input(self):
        original = self.data.copy()

        prepare_data(self.data)

        pd.testing.assert_frame_equal(
            self.data,
            original
        )

    def test_six_charts_generated(self):
        with tempfile.TemporaryDirectory() as temp_dir:

            charts = create_visualizations(
                self.data,
                output_dir=temp_dir
            )

            self.assertEqual(len(charts), 6)

            for chart in charts:
                self.assertTrue(Path(chart).exists())

    def test_chart_files_are_png(self):
        with tempfile.TemporaryDirectory() as temp_dir:

            charts = create_visualizations(
                self.data,
                output_dir=temp_dir
            )

            for chart in charts:
                self.assertTrue(
                    str(chart).endswith(".png")
                )


    def test_blank_well_name_rejected(self):
        invalid = self.data.copy()
        invalid.loc[0, "well_name"] = "   "

        with self.assertRaises(ValueError):
            validate_visualization_data(invalid)

    def test_infinite_measurements_rejected(self):
        for column in [
            "oil_rate", "gas_rate", "water_rate",
            "flowing_pressure", "water_cut"
        ]:
            for value in [float("inf"), float("-inf")]:
                with self.subTest(column=column, value=value):
                    invalid = self.data.copy()
                    invalid[column] = invalid[column].astype(float)
                    invalid.loc[0, column] = value

                    with self.assertRaises(ValueError):
                        validate_visualization_data(invalid)

    def test_negative_production_rejected(self):
        for column in ["oil_rate", "gas_rate", "water_rate"]:
            invalid = self.data.copy()
            invalid.loc[0, column] = -1

            with self.subTest(column=column):
                with self.assertRaises(ValueError):
                    validate_visualization_data(invalid)

    def test_non_positive_pressure_rejected(self):
        invalid = self.data.copy()
        invalid.loc[0, "flowing_pressure"] = 0

        with self.assertRaises(ValueError):
            validate_visualization_data(invalid)

    def test_water_cut_outside_range_rejected(self):
        for value in [-1, 101]:
            invalid = self.data.copy()
            invalid.loc[0, "water_cut"] = value

            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    validate_visualization_data(invalid)

    def test_invalid_date_rejected(self):
        invalid = self.data.copy()
        invalid.loc[0, "date"] = "not-a-date"

        with self.assertRaises(ValueError):
            validate_visualization_data(invalid)

    def test_duplicate_well_date_rejected(self):
        invalid = self.data.copy()
        invalid.loc[1, "date"] = invalid.loc[0, "date"]
        invalid.loc[1, "well_name"] = invalid.loc[0, "well_name"]

        with self.assertRaises(ValueError):
            validate_visualization_data(invalid)


if __name__ == "__main__":
    unittest.main()
