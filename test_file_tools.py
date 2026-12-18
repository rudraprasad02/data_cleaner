
import io
import unittest

from PIL import Image
from openpyxl import Workbook, load_workbook
from pypdf import PdfReader, PdfWriter

from file_tools import (
    format_file_size,
    calculate_savings,
    resize_photo,
    optimize_pdf,
    optimize_excel,
    convert_file_size,
    target_size_savings,
)


class TestFileTools(unittest.TestCase):

    def test_format_file_size(self):
        self.assertEqual(format_file_size(500), "500 B")
        self.assertEqual(format_file_size(1024), "1.00 KB")
        self.assertEqual(
            format_file_size(5 * 1024 * 1024),
            "5.00 MB"
        )

    def test_calculate_savings(self):
        self.assertEqual(calculate_savings(100, 60), 40)
        self.assertEqual(calculate_savings(100, 120), 0)
        self.assertEqual(calculate_savings(0, 50), 0)

    def test_convert_file_size(self):
        self.assertEqual(convert_file_size(1, "GB", "MB"), 1024)
        self.assertEqual(convert_file_size(1, "MB", "KB"), 1024)
        self.assertEqual(convert_file_size(1024, "KB", "MB"), 1)

    def test_target_size_savings(self):
        reduction, percentage = target_size_savings(20, 5)

        self.assertEqual(reduction, 15)
        self.assertEqual(percentage, 75)

    def test_resize_photo(self):
        image = Image.new("RGB", (2000, 1000), "blue")
        uploaded_file = io.BytesIO()
        image.save(uploaded_file, format="PNG")
        uploaded_file.seek(0)

        output, new_size = resize_photo(
            uploaded_file,
            max_width=1000,
            max_height=800,
            quality=80,
            output_format="JPEG"
        )

        resized_image = Image.open(output)

        self.assertLessEqual(new_size[0], 1000)
        self.assertLessEqual(new_size[1], 800)
        self.assertEqual(resized_image.format, "JPEG")

    def test_resize_photo_target_size(self):
        image = Image.new("RGB", (1200, 800), "blue")
        uploaded_file = io.BytesIO()
        image.save(uploaded_file, format="PNG")
        uploaded_file.seek(0)

        target_bytes = 100 * 1024

        output, dimensions = resize_photo(
            uploaded_file,
            max_width=1200,
            max_height=800,
            quality=80,
            output_format="JPEG",
            target_size_bytes=target_bytes,
        )

        self.assertLessEqual(output.getbuffer().nbytes, target_bytes)
        self.assertGreater(dimensions[0], 0)
        self.assertGreater(dimensions[1], 0)

    def test_resize_photo_unreachable_target(self):
        image = Image.new("RGB", (300, 200), "red")
        uploaded_file = io.BytesIO()
        image.save(uploaded_file, format="PNG")
        uploaded_file.seek(0)

        output, dimensions = resize_photo(
            uploaded_file,
            quality=10,
            output_format="JPEG",
            target_size_bytes=1,
        )

        self.assertGreater(output.getbuffer().nbytes, 0)
        self.assertGreater(dimensions[0], 0)


    def test_optimize_pdf(self):
        original = io.BytesIO()

        writer = PdfWriter()
        writer.add_blank_page(width=300, height=300)
        writer.write(original)
        original.seek(0)

        optimized = optimize_pdf(original)
        reader = PdfReader(optimized)

        self.assertEqual(len(reader.pages), 1)

    def test_optimize_excel(self):
        workbook = Workbook()
        sheet = workbook.active

        sheet["A1"] = "Name"
        sheet["A2"] = "Rudra"
        sheet["A3"] = None
        sheet["A4"] = None

        uploaded_file = io.BytesIO()
        workbook.save(uploaded_file)
        uploaded_file.seek(0)

        optimized = optimize_excel(
            uploaded_file,
            remove_empty_rows=True
        )

        result_workbook = load_workbook(optimized)
        result_sheet = result_workbook.active

        self.assertEqual(result_sheet["A1"].value, "Name")
        self.assertEqual(result_sheet["A2"].value, "Rudra")
        self.assertEqual(result_sheet.max_row, 2)


if __name__ == "__main__":
    unittest.main()

