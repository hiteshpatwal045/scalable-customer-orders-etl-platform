import numpy as np
import pandas as pd

from src.validate import (
  duplicate_ids,
  hash_ids,
  invalid_date,
  invalid_email,
  invalid_price,
  long_name,
  missing_state,
  negative_quantity,
  null_category,
  validate_chunk,
)


def test_invalid_email():
  df = pd.DataFrame({"Email": ["a@email.com", "a@email", "a.email.com", None]})
  assert invalid_email(df).tolist() == [False, True, True, True]


def test_invalid_date():
  df = pd.DataFrame({"Order_Date": ["2024-01-15", "2024-14-01", "2024-02-30", "not-a-date"]})
  assert invalid_date(df).tolist() == [False, True, True, True]


def test_null_category():
  df = pd.DataFrame({"Product_Category": ["Toys", "-", None]})
  assert null_category(df).tolist() == [False, True, True]


def test_negative_quantity():
  df = pd.DataFrame({"Quantity": ["1", "0", "-2", "abc"]})
  assert negative_quantity(df).tolist() == [False, False, True, True]


def test_invalid_price():
  df = pd.DataFrame({"Unit_Price": ["100", "0", "-5", "ABC"]})
  assert invalid_price(df).tolist() == [False, True, True, True]


def test_missing_state():
  df = pd.DataFrame({"State": ["Goa", None]})
  assert missing_state(df).tolist() == [False, True]


def test_long_name_boundary():
  df = pd.DataFrame({"Customer_Name": ["X" * 30, "X" * 31]})
  assert long_name(df).tolist() == [False, True]


def test_duplicate_inside_one_chunk():
  df = pd.DataFrame({"Order_ID": ["A", "B", "A"]})
  seen = np.array([], dtype="uint64")
  assert duplicate_ids(df, seen).tolist() == [False, False, True]


def test_duplicate_from_an_earlier_chunk():
  earlier = pd.DataFrame({"Order_ID": ["A", "B"]})
  seen = hash_ids(earlier)
  df = pd.DataFrame({"Order_ID": ["B", "C"]})
  assert duplicate_ids(df, seen).tolist() == [True, False]


def test_validate_chunk_splits_rows_and_gives_reasons():
  df = pd.DataFrame({
    "Order_ID": ["A1", "A2", "A3"],
    "Customer_Name": ["Amit", "Riya", "Neha"],
    "Email": ["amit@email.com", "riya@email", "neha@email.com"],
    "Order_Date": ["2024-01-15", "2024-01-16", "2024-14-01"],
    "Product_Category": ["Toys", "Books", "Toys"],
    "Quantity": [1, 2, 3],
    "Unit_Price": ["100", "200", "300"],
    "State": ["Goa", "Goa", None],
  })
  seen = np.array([], dtype="uint64")
  clean, rejects = validate_chunk(df, seen)

  assert clean["Order_ID"].tolist() == ["A1"]
  assert rejects["Order_ID"].tolist() == ["A2", "A3"]
  assert rejects["Reject_Reason"].tolist() == ["Invalid email", "Invalid date; Missing state"]