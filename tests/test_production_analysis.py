
import unittest
import pandas as pd

from src.production_analysis import (
    validate_analysis_data,
    analyze_well_performance,
    calculate_cumulative_oil,
)


class TestProductionAnalysis(unittest.TestCase):

    def setUp(self):
        self.data = pd.DataFrame({
            "date": [
                "2026-01-01",
                "2026-01-02",
                "2026-01-01",
                "2026-01-02",
            ],
            "well_name": [
                "TAURA-01",
                "TAURA-01",
                "KANO-01",
                "KANO-01",
            ],
            "oil_rate": [800, 700, 600, 500],
            "gas_rate": [1200, 1100, 900, 800],
            "water_rate": [200, 300, 400, 500],
            "flowing_pressure": [1800, 1700, 1600, 1500],
            "water_cut": [20, 30, 40, 50],
        })

    def test_valid_data_accepted(self):
        self.assertTrue(
            validate_analysis_data(self.data)
        )

    def test_non_dataframe_rejected(self):
        with self.assertRaises(TypeError):
            validate_analysis_data([1, 2, 3])

    def test_missing_column_rejected(self):
        invalid = self.data.drop(
            columns=["oil_rate"]
        )

        with self.assertRaises(ValueError):
            validate_analysis_data(invalid)

    def test_empty_dataset_rejected(self):
        empty = self.data.iloc[0:0].copy()

        with self.assertRaises(ValueError):
            validate_analysis_data(empty)

    def test_missing_numeric_value_rejected(self):
        invalid = self.data.copy()
        invalid.loc[0, "oil_rate"] = None

        with self.assertRaises(ValueError):
            validate_analysis_data(invalid)

    def test_negative_production_rejected(self):
        invalid = self.data.copy()
        invalid.loc[0, "oil_rate"] = -100

        with self.assertRaises(ValueError):
            validate_analysis_data(invalid)

    def test_nonnumeric_production_rejected(self):
        invalid = self.data.copy()
        invalid["oil_rate"] = invalid["oil_rate"].astype(object)
        invalid.loc[0, "oil_rate"] = "invalid"

        with self.assertRaises(TypeError):
            validate_analysis_data(invalid)

    def test_two_wells_analyzed(self):
        result = analyze_well_performance(self.data)

        self.assertEqual(len(result), 2)

    def test_total_oil_calculation(self):
        result = analyze_well_performance(self.data)

        taura = result[
            result["well_name"] == "TAURA-01"
        ].iloc[0]

        self.assertEqual(taura["total_oil"], 1500)

    def test_total_gas_calculation(self):
        result = analyze_well_performance(self.data)

        taura = result[
            result["well_name"] == "TAURA-01"
        ].iloc[0]

        self.assertEqual(taura["total_gas"], 2300)

    def test_total_water_calculation(self):
        result = analyze_well_performance(self.data)

        taura = result[
            result["well_name"] == "TAURA-01"
        ].iloc[0]

        self.assertEqual(taura["total_water"], 500)

    def test_average_oil_rate(self):
        result = analyze_well_performance(self.data)

        taura = result[
            result["well_name"] == "TAURA-01"
        ].iloc[0]

        self.assertEqual(taura["average_oil_rate"], 750)

    def test_gor_calculation(self):
        result = analyze_well_performance(self.data)

        taura = result[
            result["well_name"] == "TAURA-01"
        ].iloc[0]

        self.assertEqual(taura["gor"], 1.53)

    def test_water_cut_calculation(self):
        result = analyze_well_performance(self.data)

        taura = result[
            result["well_name"] == "TAURA-01"
        ].iloc[0]

        expected = (500 / 2000) * 100

        self.assertEqual(
            taura["water_cut"],
            expected
        )

    def test_production_days(self):
        result = analyze_well_performance(self.data)

        taura = result[
            result["well_name"] == "TAURA-01"
        ].iloc[0]

        self.assertEqual(
            taura["production_days"],
            2
        )

    def test_cumulative_oil_calculation(self):
        result = calculate_cumulative_oil(self.data)

        taura = result[
            result["well_name"] == "TAURA-01"
        ]

        self.assertEqual(
            taura["cumulative_oil"].tolist(),
            [800, 1500]
        )

    def test_cumulative_oil_resets_for_each_well(self):
        result = calculate_cumulative_oil(self.data)

        kano = result[
            result["well_name"] == "KANO-01"
        ]

        self.assertEqual(
            kano["cumulative_oil"].tolist(),
            [600, 1100]
        )

    def test_cumulative_oil_does_not_change_input(self):
        original = self.data.copy()

        calculate_cumulative_oil(self.data)

        pd.testing.assert_frame_equal(
            self.data,
            original
        )


    def test_infinite_measurements_rejected(self):
        for column in [
            "oil_rate",
            "gas_rate",
            "water_rate",
            "flowing_pressure",
            "water_cut",
        ]:
            for value in [float("inf"), float("-inf")]:
                with self.subTest(column=column, value=value):
                    invalid = self.data.copy()
                    invalid[column] = invalid[column].astype(float)
                    invalid.loc[0, column] = value

                    with self.assertRaises(ValueError):
                        validate_analysis_data(invalid)

    def test_non_positive_pressure_rejected(self):
        for value in [0, -1]:
            invalid = self.data.copy()
            invalid.loc[0, "flowing_pressure"] = value

            with self.assertRaises(ValueError):
                validate_analysis_data(invalid)

    def test_water_cut_outside_range_rejected(self):
        for value in [-1, 101]:
            invalid = self.data.copy()
            invalid.loc[0, "water_cut"] = value

            with self.assertRaises(ValueError):
                validate_analysis_data(invalid)

    def test_missing_well_name_rejected(self):
        invalid = self.data.copy()
        invalid.loc[0, "well_name"] = None

        with self.assertRaises(ValueError):
            validate_analysis_data(invalid)

    def test_blank_well_name_rejected(self):
        invalid = self.data.copy()
        invalid.loc[0, "well_name"] = "   "

        with self.assertRaises(ValueError):
            validate_analysis_data(invalid)

    def test_invalid_date_rejected(self):
        invalid = self.data.copy()
        invalid.loc[0, "date"] = "not-a-date"

        with self.assertRaises(ValueError):
            validate_analysis_data(invalid)

    def test_duplicate_well_date_rejected(self):
        invalid = pd.concat(
            [self.data, self.data.iloc[[0]]],
            ignore_index=True
        )

        with self.assertRaises(ValueError):
            validate_analysis_data(invalid)

    def test_same_date_for_different_wells_allowed(self):
        self.assertTrue(validate_analysis_data(self.data))


if __name__ == "__main__":
    unittest.main()
