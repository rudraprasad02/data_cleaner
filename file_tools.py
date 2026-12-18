
import io
import math
from PIL import Image
from pypdf import PdfReader, PdfWriter
from openpyxl import load_workbook


def format_file_size(size_bytes):
    """Convert bytes into a readable KB, MB or GB value."""
    if size_bytes < 1024:
        return f"{size_bytes} B"

    if size_bytes < 1024 ** 2:
        return f"{size_bytes / 1024:.2f} KB"

    if size_bytes < 1024 ** 3:
        return f"{size_bytes / (1024 ** 2):.2f} MB"

    return f"{size_bytes / (1024 ** 3):.2f} GB"


def calculate_savings(original_size, compressed_size):
    """Calculate file-size reduction percentage."""
    if original_size <= 0:
        return 0

    return max(
        0,
        ((original_size - compressed_size) / original_size) * 100
    )


def resize_photo(
    uploaded_file,
    max_width=1920,
    max_height=1080,
    quality=80,
    output_format="JPEG",
    target_size_bytes=None,
):
    """Resize and compress an image, optionally aiming for a target size."""
    image = Image.open(uploaded_file)
    image.thumbnail((max_width, max_height))

    output_format = output_format.upper()

    if output_format not in ("JPEG", "WEBP", "PNG"):
        raise ValueError("Unsupported image output format.")

    def encode_image(source_image, selected_quality):
        candidate = source_image.copy()

        if output_format == "JPEG":
            if candidate.mode != "RGB":
                candidate = candidate.convert("RGB")
            save_options = {
                "format": "JPEG",
                "quality": selected_quality,
                "optimize": True,
            }
        elif output_format == "WEBP":
            save_options = {
                "format": "WEBP",
                "quality": selected_quality,
                "method": 6,
            }
        else:
            save_options = {
                "format": "PNG",
                "optimize": True,
            }

        buffer = io.BytesIO()
        candidate.save(buffer, **save_options)
        return buffer, candidate.size

    # PNG uses lossless optimization. An arbitrary target cannot be guaranteed.
    if target_size_bytes is None or output_format == "PNG":
        output, dimensions = encode_image(image, quality)
        output.seek(0)
        return output, dimensions

    if target_size_bytes <= 0:
        raise ValueError("Target size must be greater than zero.")

    best_output = None
    best_dimensions = image.size

    # Try the largest dimensions and highest quality that fit the target.
    scales = [1.0, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3]
    qualities = [quality] + [q for q in range(quality - 10, 19, -10) if q < quality]

    for scale in scales:
        width = max(1, int(image.width * scale))
        height = max(1, int(image.height * scale))
        candidate = image.resize((width, height), Image.Resampling.LANCZOS)

        for selected_quality in qualities:
            output, dimensions = encode_image(candidate, selected_quality)

            if best_output is None or output.getbuffer().nbytes < best_output.getbuffer().nbytes:
                best_output = output
                best_dimensions = dimensions

            if output.getbuffer().nbytes <= target_size_bytes:
                output.seek(0)
                return output, dimensions

    best_output.seek(0)
    return best_output, best_dimensions

def optimize_pdf(uploaded_file):
    """Rewrite a PDF with basic structural optimization."""

    reader = PdfReader(uploaded_file)

    if reader.is_encrypted:
        raise ValueError(
            "Password-protected PDFs are not supported."
        )

    writer = PdfWriter()

    for page in reader.pages:
        writer.add_page(page)

    output = io.BytesIO()
    writer.write(output)
    output.seek(0)

    return output


def optimize_excel(uploaded_file, remove_empty_rows=False):
    """Save an Excel workbook and optionally remove empty rows."""

    workbook = load_workbook(
        uploaded_file,
        data_only=False
    )

    if remove_empty_rows:
        for worksheet in workbook.worksheets:
            for row_index in range(
                worksheet.max_row,
                0,
                -1
            ):
                if all(
                    worksheet.cell(row_index, col_index).value is None
                    for col_index in range(
                        1,
                        worksheet.max_column + 1
                    )
                ):
                    worksheet.delete_rows(row_index)

    output = io.BytesIO()

    workbook.save(output)
    output.seek(0)

    return output


def convert_file_size(value, from_unit, to_unit):
    """Convert between KB, MB and GB using 1024-based units."""

    units = {
        "KB": 1024,
        "MB": 1024 ** 2,
        "GB": 1024 ** 3
    }

    if from_unit not in units or to_unit not in units:
        raise ValueError("Choose KB, MB or GB.")

    bytes_value = value * units[from_unit]
    return bytes_value / units[to_unit]


def target_size_savings(original_mb, target_mb):
    """Calculate how much file size must be reduced."""

    if original_mb <= 0 or target_mb < 0:
        raise ValueError("Enter valid file sizes.")

    reduction_mb = max(0, original_mb - target_mb)

    reduction_percentage = (
        reduction_mb / original_mb
    ) * 100

    return reduction_mb, reduction_percentage

