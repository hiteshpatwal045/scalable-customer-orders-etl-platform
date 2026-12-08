import pandas as pd


def convert_types(df):
  df = df.copy()
  df["Unit_Price"] = pd.to_numeric(df["Unit_Price"])
  df["Quantity"] = df["Quantity"].astype(int)
  df["Order_Date"] = pd.to_datetime(df["Order_Date"])
  return df


def get_segment(amount):
  if amount >= 50000:
    return "Premium"
  elif amount >= 20000:
    return "Gold"
  elif amount >= 5000:
    return "Silver"
  else:
    return "Standard"


def add_columns(df):
  df["Order_Amount"] = df["Quantity"] * df["Unit_Price"]
  df["Customer_Segment"] = df["Order_Amount"].apply(get_segment)
  return df


def transform_chunk(df):
  df = convert_types(df)
  df = add_columns(df)
  return df