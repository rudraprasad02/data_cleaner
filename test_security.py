
import io
import unittest
import zipfile

import pandas as pd
from PIL import Image
from pypdf import PdfWriter

from security import (
    validate_upload_size,
    validate_csv,
    validate_excel,
    validate_image,
    validate_pdf,
)


class TestSecurity(unittest.TestCase):

    def test_empty_upload_rejected(self):
        with self.assertRaises(ValueError):
            validate_upload_size(io.BytesIO(b""))

    def test_large_upload_rejected(self):
        file = io.BytesIO(b"x" * (10 * 1024 * 1024 + 1))
        with self.assertRaises(ValueError):
            validate_upload_size(file)

    def test_valid_csv(self):
        file = io.BytesIO(b"name,age\nAlice,24\nBob,25\n")
        result = validate_csv(file)
        self.assertEqual(len(result), 2)

    def test_invalid_csv_encoding(self):
        file = io.BytesIO(b"\xff\xfe\xff")
        with self.assertRaises(ValueError):
            validate_csv(file)

    def test_valid_excel(self):
        buffer = io.BytesIO()
        pd.DataFrame({
            "name": ["Alice", "Bob"],
            "age": [24, 25],
        }).to_excel(buffer, index=False)
        buffer.seek(0)

        result = validate_excel(buffer)
        self.assertEqual(len(result), 2)

    def test_invalid_excel(self):
        file = io.BytesIO(b"not an excel workbook")
        with self.assertRaises(ValueError):
            validate_excel(file)

    def test_valid_image(self):
        buffer = io.BytesIO()
        Image.new("RGB", (100, 100)).save(buffer, format="PNG")
        buffer.seek(0)

        self.assertTrue(validate_image(buffer))

    def test_invalid_image(self):
        file = io.BytesIO(b"not an image")
        with self.assertRaises(ValueError):
            validate_image(file)

    def test_valid_pdf(self):
        buffer = io.BytesIO()
        writer = PdfWriter()
        writer.add_blank_page(width=100, height=100)
        writer.write(buffer)
        buffer.seek(0)

        self.assertTrue(validate_pdf(buffer))

    def test_invalid_pdf(self):
        file = io.BytesIO(b"not a PDF")
        with self.assertRaises(ValueError):
            validate_pdf(file)


if __name__ == "__main__":
    unittest.main()

