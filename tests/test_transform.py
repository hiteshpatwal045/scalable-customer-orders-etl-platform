import pandas as pd

from src.transform import add_columns, convert_types, get_segment


def test_segment_boundaries():
  cases = [
    (0, "Standard"),
    (4999, "Standard"),
    (5000, "Silver"),
    (19999, "Silver"),
    (20000, "Gold"),
    (49999, "Gold"),
    (50000, "Premium"),
  ]
  for amount, expected in cases:
    assert get_segment(amount) == expected


def test_convert_types():
  df = pd.DataFrame({
    "Unit_Price": ["100", "250.5"],
    "Quantity": [1.0, 2.0],
    "Order_Date": ["2024-01-15", "2024-02-20"],
  })
  out = convert_types(df)
  assert out["Unit_Price"].tolist() == [100.0, 250.5]
  assert out["Quantity"].tolist() == [1, 2]
  assert str(out["Order_Date"].dtype).startswith("datetime64")


def test_add_columns():
  df = pd.DataFrame({"Quantity": [2, 1], "Unit_Price": [15000.0, 2000.0]})
  out = add_columns(df)
  assert out["Order_Amount"].tolist() == [30000.0, 2000.0]
  assert out["Customer_Segment"].tolist() == ["Gold", "Standard"]