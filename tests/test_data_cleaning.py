
import unittest
import pandas as pd

from src.data_cleaning import (
    clean_dataset,
    generate_quality_report,
)


class TestDataCleaning(unittest.TestCase):

    def setUp(self):
        self.data = pd.DataFrame({
            "date": ["2026-01-01", "2026-01-02"],
            "well_name": ["TAURA-01", "TAURA-02"],
            "oil_rate": [800, 700],
            "gas_rate": [1200, 1100],
            "water_rate": [200, 300],
            "flowing_pressure": [1800, 1700],
            "water_cut": [20, 30],
        })

    def test_valid_data_is_preserved(self):
        result = clean_dataset(self.data)
        self.assertEqual(len(result), 2)

    def test_missing_column_rejected(self):
        invalid = self.data.drop(columns=["oil_rate"])

        with self.assertRaises(ValueError):
            clean_dataset(invalid)

    def test_missing_date_removed(self):
        invalid = self.data.copy()
        invalid.loc[0, "date"] = None

        result = clean_dataset(invalid)
        self.assertEqual(len(result), 1)

    def test_negative_oil_rate_removed(self):
        invalid = self.data.copy()
        invalid.loc[0, "oil_rate"] = -100

        result = clean_dataset(invalid)
        self.assertEqual(len(result), 1)

    def test_negative_gas_rate_removed(self):
        invalid = self.data.copy()
        invalid.loc[0, "gas_rate"] = -100

        result = clean_dataset(invalid)
        self.assertEqual(len(result), 1)

    def test_negative_water_rate_removed(self):
        invalid = self.data.copy()
        invalid.loc[0, "water_rate"] = -100

        result = clean_dataset(invalid)
        self.assertEqual(len(result), 1)

    def test_invalid_pressure_removed(self):
        invalid = self.data.copy()
        invalid.loc[0, "flowing_pressure"] = 0

        result = clean_dataset(invalid)
        self.assertEqual(len(result), 1)

    def test_invalid_water_cut_recalculated(self):
        invalid = self.data.copy()
        invalid.loc[0, "water_cut"] = 150

        result = clean_dataset(invalid)

        self.assertEqual(len(result), 2)
        self.assertAlmostEqual(
            result.iloc[0]["water_cut"],
            20.0
        )

    def test_water_cut_is_recalculated(self):
        invalid = self.data.copy()
        invalid.loc[0, "water_cut"] = 99

        result = clean_dataset(invalid)

        self.assertAlmostEqual(
            result.iloc[0]["water_cut"],
            20.0
        )

    def test_duplicate_records_removed(self):
        invalid = pd.concat(
            [self.data, self.data.iloc[[0]]],
            ignore_index=True
        )

        result = clean_dataset(invalid)
        self.assertEqual(len(result), 2)

    def test_missing_numeric_values_removed(self):
        invalid = self.data.copy()
        invalid.loc[0, "oil_rate"] = None

        result = clean_dataset(invalid)
        self.assertEqual(len(result), 1)

    def test_quality_report(self):
        cleaned = clean_dataset(self.data)

        report = generate_quality_report(
            self.data,
            cleaned
        )

        self.assertEqual(report["original_records"], 2)
        self.assertEqual(report["cleaned_records"], 2)
        self.assertEqual(report["removed_records"], 0)

    def test_non_dataframe_rejected(self):
        with self.assertRaises(TypeError):
            clean_dataset([1, 2, 3])


    def test_infinite_numeric_values_removed(self):
        for column in [
            "oil_rate",
            "gas_rate",
            "water_rate",
            "flowing_pressure",
        ]:
            for invalid_value in [float("inf"), float("-inf")]:
                with self.subTest(
                    column=column,
                    invalid_value=invalid_value
                ):
                    invalid = self.data.copy()
                    invalid[column] = invalid[column].astype("float64")
                    invalid.loc[0, column] = invalid_value

                    result = clean_dataset(invalid)
                    self.assertEqual(len(result), 1)

    def test_invalid_numeric_strings_removed(self):
        invalid = self.data.copy()
        invalid["oil_rate"] = invalid["oil_rate"].astype("object")
        invalid.loc[0, "oil_rate"] = "not-a-number"

        result = clean_dataset(invalid)
        self.assertEqual(len(result), 1)

    def test_blank_well_name_removed(self):
        invalid = self.data.copy()
        invalid.loc[0, "well_name"] = "   "

        result = clean_dataset(invalid)
        self.assertEqual(len(result), 1)

    def test_well_names_are_trimmed(self):
        invalid = self.data.copy()
        invalid.loc[0, "well_name"] = "  TAURA-01  "

        result = clean_dataset(invalid)

        self.assertIn("TAURA-01", result["well_name"].tolist())
        self.assertNotIn("  TAURA-01  ", result["well_name"].tolist())

    def test_invalid_date_removed(self):
        invalid = self.data.copy()
        invalid.loc[0, "date"] = "not-a-date"

        result = clean_dataset(invalid)
        self.assertEqual(len(result), 1)

    def test_records_sorted_by_well_and_date(self):
        invalid = pd.concat(
            [self.data.iloc[[1]], self.data.iloc[[0]]],
            ignore_index=True
        )

        result = clean_dataset(invalid)

        self.assertEqual(
            result.iloc[0]["well_name"],
            "TAURA-01"
        )
        self.assertEqual(
            result.iloc[1]["well_name"],
            "TAURA-02"
        )

    def test_duplicate_keeps_last_record(self):
        duplicate = self.data.iloc[[0]].copy()
        duplicate.loc[:, "oil_rate"] = 950

        invalid = pd.concat(
            [self.data, duplicate],
            ignore_index=True
        )

        result = clean_dataset(invalid)

        self.assertEqual(len(result), 2)

        taura_01 = result[
            result["well_name"] == "TAURA-01"
        ]

        self.assertEqual(
            taura_01.iloc[0]["oil_rate"],
            950
        )

    def test_zero_total_liquid_has_zero_water_cut(self):
        invalid = self.data.copy()
        invalid.loc[0, "oil_rate"] = 0
        invalid.loc[0, "water_rate"] = 0

        result = clean_dataset(invalid)

        taura_01 = result[
            result["well_name"] == "TAURA-01"
        ]

        self.assertEqual(
            taura_01.iloc[0]["water_cut"],
            0
        )


if __name__ == "__main__":
    unittest.main()
