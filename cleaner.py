import sys
import re
import pandas as pd
from pathlib import Path


def load_file(path):
    p = Path(path)
    if p.suffix.lower() == ".csv":
        return pd.read_csv(p, dtype=str)
    return pd.read_excel(p, dtype=str)
 

def clean_text(value):
    if pd.isna(value):
        return value
    return re.sub(r"\s+", " ", str(value)).strip()


def clean_phone(value):
    if pd.isna(value):
        return value

    digits = re.sub(r"\D", "", str(value))
    return digits

def looks_like_date_column(name):
    return "date" in name.lower() or "dob" in name.lower()


def looks_like_phone_column(name):
    n = name.lower()
    return "phone" in n or "mobile" in n or "contact" in n


def looks_like_name_column(name):
    return "name" in name.lower()


def clean_dataframe(df):
    report = []
    original_rows = len(df)
    df = df.copy()

    # 1. Trim extra spaces in all text cells
    before = df.copy()
    for col in df.columns:
        df[col] = df[col].map(clean_text)
    changed = int((before.fillna("") != df.fillna("")).sum().sum())
    report.append(f"Extra spaces fixed in {changed} cells")

    # 2. Name columns: Title Case
    for col in df.columns:
        if looks_like_name_column(col):
            df[col] = df[col].map(lambda v: v.title() if isinstance(v, str) else v)
            report.append(f"Names formatted in column '{col}'")

    # 3. Phone columns
    for col in df.columns:
        if looks_like_phone_column(col):
            df[col] = df[col].map(clean_phone)
            report.append(f"Phone numbers cleaned in column '{col}'")

    # 4. Date columns
    for col in df.columns:
        if looks_like_date_column(col):
            iso = pd.to_datetime(df[col], errors="coerce", format="%Y-%m-%d")
        
            rest = pd.to_datetime(df[col], errors="coerce", dayfirst=True)
            parsed = iso.fillna(rest)
            failed = int((parsed.isna() & df[col].notna()).sum())
            df[col] = parsed.dt.strftime("%Y-%m-%d")
            report.append(
                f"Dates converted in column '{col}' ({failed} could not be read and were left empty)"
            )

    # 5. Remove duplicate rows
    df = df.drop_duplicates()
    removed = original_rows - len(df)
    report.append(f"Duplicate rows removed: {removed}")

    # 6. Count empty cells, including blank strings
    empty = (
        df.isna() |
        df.apply(lambda col: col.astype("string").str.strip().eq(""))
    ).sum()

    for col, count in empty.items():
        if count > 0:
            report.append(
                f"Column '{col}' has {int(count)} empty cells (please review)"
            )

    report.append(f"Rows before: {original_rows}, rows after: {len(df)}")
    return df, report
def main():
    if len(sys.argv) < 2:
        print("Usage: python cleaner.py <file.csv or file.xlsx>")
        return

    path = Path(sys.argv[1])
    if not path.exists():
        print("File not found:", path)
        return

    df = load_file(path)
    cleaned, report = clean_dataframe(df)

    print("\n--- CHANGE REPORT ---")
    for line in report:
        print("-", line)

    print("\nPreview of cleaned data:")
    print(cleaned.head(10).to_string())

    answer = input("\nApprove and save cleaned file? (yes/no): ").strip().lower()
    if answer not in ("yes", "y", "haan", "ha"):
        print("Not approved. Nothing was saved.")
        return

    out_path = path.with_name(path.stem + "_cleaned" + path.suffix)
    if path.suffix.lower() == ".csv":
        cleaned.to_csv(out_path, index=False)
    else:
        cleaned.to_excel(out_path, index=False)

    report_path = path.with_name(path.stem + "_report.txt")
    report_path.write_text("\n".join(report), encoding="utf-8")

    print("Saved cleaned file:", out_path)
    print("Saved report:", report_path)
    print("Now upload these files to the client yourself through Upwork messages.")


if __name__ == "__main__":
    main()
