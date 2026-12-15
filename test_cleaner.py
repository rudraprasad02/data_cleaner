import unittest
import pandas as pd

from cleaner import clean_text, clean_phone, clean_dataframe


class TestDataCleaner(unittest.TestCase):

    def test_clean_text(self):
        self.assertEqual(clean_text("  Rahul   Sharma  "), "Rahul Sharma")

    def test_clean_phone(self):
        self.assertEqual(clean_phone("98765-43210"), "9876543210")
    def test_clean_international_phone(self):
        self.assertEqual(clean_phone("+1 (415) 555-2671"), "14155552671")

    def test_clean_phone_preserves_all_digits(self):
        self.assertEqual(clean_phone("+91 98765 43210"), "919876543210")

    def test_clean_dataframe_removes_duplicates(self):
        df = pd.DataFrame({
            "Name": ["rahul", "rahul"],
            "Phone": ["9876543210", "9876543210"]
        })

        cleaned, report = clean_dataframe(df)

        self.assertEqual(len(cleaned), 1)

    def test_clean_dataframe_formats_names(self):
        df = pd.DataFrame({
            "Name": ["rahul sharma"]
        })

        cleaned, report = clean_dataframe(df)

        self.assertEqual(cleaned.iloc[0]["Name"], "Rahul Sharma")


if __name__ == "__main__":
    unittest.main()
