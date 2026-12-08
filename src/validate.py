import numpy as np
import pandas as pd

EMAIL_PATTERN = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
MAX_NAME_LENGTH = 30


def invalid_email(df):
  return ~df["Email"].str.match(EMAIL_PATTERN, na=False)


def invalid_date(df):
  return pd.to_datetime(df["Order_Date"], format="%Y-%m-%d", errors="coerce").isna()


def null_category(df):
  return df["Product_Category"].isna() | (df["Product_Category"] == "-")


def negative_quantity(df):
  quantity = pd.to_numeric(df["Quantity"], errors="coerce")
  return quantity.isna() | (quantity < 0)


def invalid_price(df):
  price = pd.to_numeric(df["Unit_Price"], errors="coerce")
  return price.isna() | (price <= 0)


def missing_state(df):
  return df["State"].isna()


def long_name(df):
  return df["Customer_Name"].str.len() > MAX_NAME_LENGTH


def hash_ids(df):
  return pd.util.hash_pandas_object(df["Order_ID"], index=False).to_numpy()


def duplicate_ids(df, seen_hashes):
  repeated_in_chunk = df["Order_ID"].duplicated().to_numpy()
  seen_earlier = np.isin(hash_ids(df), seen_hashes)
  return pd.Series(repeated_in_chunk | seen_earlier, index=df.index)


RULES = {
  "Invalid email": invalid_email,
  "Invalid date": invalid_date,
  "Null product category": null_category,
  "Negative quantity": negative_quantity,
  "Invalid unit price": invalid_price,
  "Missing state": missing_state,
  "Name length > 30": long_name,
}


def validate_chunk(df, seen_hashes):
  reasons = pd.Series("", index=df.index)
  for reason, rule in RULES.items():
    failed = rule(df)
    reasons[failed] = reasons[failed] + reason + "; "

  failed = duplicate_ids(df, seen_hashes)
  reasons[failed] = reasons[failed] + "Duplicate Order ID; "

  rejected = reasons != ""
  rejects = df[rejected].copy()
  rejects["Reject_Reason"] = reasons[rejected].str.rstrip("; ")
  clean = df[~rejected]
  return clean, rejects