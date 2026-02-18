import pandas as pd


def validate_data(input_csv_path, report_path):
    df = pd.read_csv(input_csv_path)

    total_records = len(df)

    missing_summary = df.isnull().sum()

    duplicate_count = df.duplicated(subset=["detail_url"]).sum()

    # Rating validation (should be between 0 and 5)
    invalid_ratings = df[
        (df["rating"].notnull()) &
        ((df["rating"] < 0) | (df["rating"] > 5))
    ]

    # Phone format check (basic length validation)
    invalid_phones = df[
        (df["phone"].notnull()) &
        (df["phone"].astype(str).str.len() < 8)
    ]

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("DATA VALIDATION REPORT\n")
        f.write("="*40 + "\n\n")

        f.write(f"Total Records: {total_records}\n\n")

        f.write("Missing Values Per Column:\n")
        f.write(str(missing_summary))
        f.write("\n\n")

        f.write(f"Duplicate detail_url count: {duplicate_count}\n\n")

        f.write(f"Invalid Rating Count: {len(invalid_ratings)}\n")
        f.write(f"Invalid Phone Count: {len(invalid_phones)}\n")

    return {
        "total_records": total_records,
        "duplicates": duplicate_count,
        "invalid_ratings": len(invalid_ratings),
        "invalid_phones": len(invalid_phones)
    }
