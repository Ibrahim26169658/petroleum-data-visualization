
import unittest

from src.dataset_generator import generate_dataset, WELL_NAMES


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


if __name__ == "__main__":
    unittest.main()
