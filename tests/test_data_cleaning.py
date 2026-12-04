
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


if __name__ == "__main__":
    unittest.main()
