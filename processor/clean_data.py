import pandas as pd
from processor.address_parser import parse_address


def clean_data(input_path, output_path):
    df = pd.read_json(input_path)

    # Remove duplicate detail URLs
    df.drop_duplicates(subset=["detail_url"], inplace=True)

    # Strip whitespace safely
    for col in df.columns:
        df[col] = df[col].apply(lambda x: x.strip() if isinstance(x, str) else x)

    # Normalize phone safely
    if "phone" in df.columns:
        df["phone"] = df["phone"].astype(str)
        df["phone"] = df["phone"].replace("None", None)
        df["phone"] = df["phone"].str.replace(" ", "", regex=False)

    # Convert rating to numeric
    if "rating" in df.columns:
        df["rating"] = pd.to_numeric(df["rating"], errors="coerce")

    # Added hierarchical parsing here
    df[["locality", "city", "state", "pincode"]] = df["address"].apply(
        lambda x: pd.Series(parse_address(x))
    )

    df.to_csv(output_path, index=False)

    return df
