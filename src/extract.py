from pathlib import Path
import pandas as pd

from src.logger import get_logger
logger = get_logger(__name__)

INPUT_FILE = Path(__file__).resolve().parent.parent / "data" / "input" / "customer_orders_synthetic.csv"
CHUNK_SIZE = 200_000

def read_chunks(path=INPUT_FILE, chunk_size=CHUNK_SIZE):
  
  logger.info(f"Reading {path.name} in chunks of {chunk_size:,} rows")

  for number, chunk in enumerate(pd.read_csv(path, chunksize=chunk_size), start=1):
    logger.info(f"Chunk {number}: {len(chunk):,} rows")
    yield chunk

