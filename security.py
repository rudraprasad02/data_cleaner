import csv
import zipfile
import warnings

import pandas as pd
from PIL import Image
from openpyxl import load_workbook
from pypdf import PdfReader


# Upload limits
MAX_UPLOAD_SIZE = 10 * 1024 * 1024

# Dataset limits
MAX_DATA_ROWS = 100_000
MAX_DATA_COLUMNS = 100
MAX_CELL_CHARACTERS = 1_000_000

# Excel archive limits
MAX_EXCEL_FILES = 2_000
MAX_EXCEL_UNCOMPRESSED_SIZE = 100 * 1024 * 1024
MAX_EXCEL_COMPRESSION_RATIO = 100
MAX_EXCEL_SHEETS = 10

# Image limits
MAX_IMAGE_PIXELS = 20_000_000

# PDF limits
MAX_PDF_PAGES = 200


def validate_upload_size(uploaded_file):
    """Reject missing, empty, or oversized uploads."""

    if uploaded_file is None:
        raise ValueError("Please select a file.")

    size = getattr(uploaded_file, "size", None)

    if size is None:
        try:
            size = uploaded_file.getbuffer().nbytes
        except (AttributeError, TypeError):
            raise ValueError("Unable to determine file size.") from None

    if size <= 0:
        raise ValueError("The uploaded file is empty.")

    if size > MAX_UPLOAD_SIZE:
        raise ValueError("File exceeds the 10 MB upload limit.")

    return True


def validate_csv(uploaded_file):
    """Check CSV encoding, structure, dimensions, and cell sizes."""

    validate_upload_size(uploaded_file)
    uploaded_file.seek(0)

    try:
        csv.field_size_limit(MAX_CELL_CHARACTERS)

        text_file = (
            uploaded_file.getvalue()
            .decode("utf-8-sig")
        )

        reader = csv.reader(
            text_file.splitlines(),
            strict=True,
        )

        header = next(reader, None)

        if not header or not any(header):
            raise ValueError("CSV contains no valid header.")

        if len(header) > MAX_DATA_COLUMNS:
            raise ValueError("CSV exceeds the 100 column limit.")

        row_count = 0

        for row in reader:
            if not row:
                continue

            row_count += 1

            if row_count > MAX_DATA_ROWS:
                raise ValueError("CSV exceeds the 100,000 row limit.")

            if len(row) > MAX_DATA_COLUMNS:
                raise ValueError("CSV exceeds the 100 column limit.")

            if len(row) != len(header):
                raise ValueError("CSV contains inconsistent row lengths.")

        uploaded_file.seek(0)

        dataframe = pd.read_csv(
            uploaded_file,
            dtype=str,
            encoding="utf-8-sig",
            nrows=MAX_DATA_ROWS + 1,
            on_bad_lines="error",
        )

        if dataframe.empty or len(dataframe.columns) == 0:
            raise ValueError("CSV contains no usable data.")

        return dataframe

    except ValueError:
        raise

    except (UnicodeDecodeError, csv.Error, pd.errors.ParserError):
        raise ValueError("Invalid or unsupported CSV file.") from None

    except Exception:
        raise ValueError("Unable to safely read this CSV file.") from None

    finally:
        uploaded_file.seek(0)


def validate_excel(uploaded_file):
    """Check Excel archive structure and workbook dimensions."""

    validate_upload_size(uploaded_file)
    uploaded_file.seek(0)

    try:
        with zipfile.ZipFile(uploaded_file) as archive:
            members = archive.infolist()

            if len(members) > MAX_EXCEL_FILES:
                raise ValueError("Excel workbook contains too many files.")

            total_size = sum(item.file_size for item in members)

            if total_size > MAX_EXCEL_UNCOMPRESSED_SIZE:
                raise ValueError("Excel workbook expands beyond the allowed size.")

            for item in members:
                if item.file_size > 0:
                    ratio = item.file_size / max(item.compress_size, 1)

                    if ratio > MAX_EXCEL_COMPRESSION_RATIO:
                        raise ValueError("Excel workbook has suspicious compression.")

            filenames = set(archive.namelist())

            if (
                "[Content_Types].xml" not in filenames
                or "xl/workbook.xml" not in filenames
            ):
                raise ValueError("Invalid Excel workbook.")

            if any(name.endswith("vbaProject.bin") for name in filenames):
                raise ValueError("Macro-enabled workbooks are not supported.")

            bad_file = archive.testzip()

            if bad_file is not None:
                raise ValueError("Excel workbook contains a damaged file.")

        uploaded_file.seek(0)

        workbook = load_workbook(
            uploaded_file,
            read_only=True,
            data_only=True,
            keep_links=False,
        )

        try:
            if len(workbook.worksheets) > MAX_EXCEL_SHEETS:
                raise ValueError("Excel workbook contains too many sheets.")

            if not workbook.worksheets:
                raise ValueError("Excel workbook contains no worksheets.")

            for worksheet in workbook.worksheets:
                if worksheet.max_row > MAX_DATA_ROWS:
                    raise ValueError("Excel exceeds the 100,000 row limit.")

                if worksheet.max_column > MAX_DATA_COLUMNS:
                    raise ValueError("Excel exceeds the 100 column limit.")

        finally:
            workbook.close()

        uploaded_file.seek(0)

        dataframe = pd.read_excel(
            uploaded_file,
            dtype=str,
            engine="openpyxl",
            sheet_name=0,
        )

        if dataframe.empty or len(dataframe.columns) == 0:
            raise ValueError("Excel workbook contains no usable data.")

        return dataframe

    except ValueError:
        raise

    except Exception:
        raise ValueError("Invalid or unsupported Excel file.") from None

    finally:
        uploaded_file.seek(0)


def validate_image(uploaded_file):
    """Verify image format, dimensions, and animation limits."""

    validate_upload_size(uploaded_file)
    uploaded_file.seek(0)

    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", Image.DecompressionBombWarning)

            with Image.open(uploaded_file) as image:
                if image.format not in ("JPEG", "PNG", "WEBP"):
                    raise ValueError("Unsupported image format.")

                if image.width * image.height > MAX_IMAGE_PIXELS:
                    raise ValueError("Image dimensions are too large.")

                if getattr(image, "n_frames", 1) > 1:
                    raise ValueError("Animated images are not supported.")

                image.verify()

        return True

    except ValueError:
        raise

    except Exception:
        raise ValueError("Invalid or unsupported image file.") from None

    finally:
        uploaded_file.seek(0)


def validate_pdf(uploaded_file):
    """Verify PDF signature, encryption, and page count."""

    validate_upload_size(uploaded_file)
    uploaded_file.seek(0)

    try:
        if uploaded_file.read(5) != b"%PDF-":
            raise ValueError("Invalid PDF file.")

        uploaded_file.seek(0)

        reader = PdfReader(uploaded_file, strict=True)

        if reader.is_encrypted:
            raise ValueError("Password-protected PDFs are not supported.")

        if len(reader.pages) > MAX_PDF_PAGES:
            raise ValueError("PDF exceeds the 200 page limit.")

        return True

    except ValueError:
        raise

    except Exception:
        raise ValueError("Invalid or unsupported PDF file.") from None

    finally:
        uploaded_file.seek(0)
