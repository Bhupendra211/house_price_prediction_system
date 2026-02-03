import pandas as pd


def preprocess_data(df):

    # Clean column names
    df.columns = df.columns.str.strip().str.lower()

    # Drop useless text columns (for now)
    drop_cols = [
        "description",
        "features",
        "nearbylocations",
        "address",
        "areawithtype",
        "furnishdetails",
        "property_name"
    ]

    df = df.drop(columns=drop_cols, errors="ignore")

    # Drop rows where price or area is missing
    df = df.dropna(subset=["price", "area"])

    # Fill remaining missing values
    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = df[col].fillna("unknown")
        else:
            df[col] = df[col].fillna(df[col].median())

    # Encode categorical columns
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype("category").cat.codes

    # Convert all to numeric
    df = df.apply(pd.to_numeric, errors="coerce")

    # Remove corrupted rows
    df = df.dropna()

    return df
