from sqlalchemy import create_engine, text

from src import config
from src.logger import get_logger

logger = get_logger(__name__)

BATCH_SIZE = 10_000

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS customer_orders (
  order_id VARCHAR(15) PRIMARY KEY,
  customer_id VARCHAR(15) NOT NULL,
  customer_name VARCHAR(30) NOT NULL,
  email VARCHAR(100) NOT NULL,
  order_date DATE NOT NULL,
  product_category VARCHAR(30) NOT NULL,
  quantity INT,
  unit_price DECIMAL(10,2),
  order_amount DECIMAL(12,2),
  customer_segment VARCHAR(20),
  state VARCHAR(30)
)
"""

INSERT_SQL = text("""
INSERT INTO customer_orders
(order_id, customer_id, customer_name, email, order_date, product_category,
 quantity, unit_price, order_amount, customer_segment, state)
VALUES
(:order_id, :customer_id, :customer_name, :email, :order_date, :product_category,
 :quantity, :unit_price, :order_amount, :customer_segment, :state)
ON DUPLICATE KEY UPDATE
customer_id = VALUES(customer_id),
customer_name = VALUES(customer_name),
email = VALUES(email),
order_date = VALUES(order_date),
product_category = VALUES(product_category),
quantity = VALUES(quantity),
unit_price = VALUES(unit_price),
order_amount = VALUES(order_amount),
customer_segment = VALUES(customer_segment),
state = VALUES(state)
""")


def create_database():
  server_url = config.database_url._replace(database=None)
  server_engine = create_engine(server_url)
  with server_engine.begin() as conn:
    conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {config.database_url.database}"))
  server_engine.dispose()


def create_table():
  with config.engine.begin() as conn:
    conn.execute(text(CREATE_TABLE_SQL))


def load_chunk(df):
  df = df.copy()
  df.columns = [column.lower() for column in df.columns]
  df["order_date"] = df["order_date"].dt.date
  rows = df.to_dict("records")

  for start in range(0, len(rows), BATCH_SIZE):
    batch = rows[start:start + BATCH_SIZE]
    with config.engine.begin() as conn:
      conn.execute(INSERT_SQL, batch)

  return len(rows)