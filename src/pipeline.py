from pathlib import Path

import numpy as np

from src.extract import read_chunks
from src.load import create_database, create_table, load_chunk
from src.logger import get_logger
from src.transform import transform_chunk
from src.validate import hash_ids, validate_chunk

logger = get_logger(__name__)

REJECTS_FILE = Path(__file__).resolve().parent.parent / "data" / "rejects" / "rejects.csv"
CLEAN_FILE = Path(__file__).resolve().parent.parent / "data" / "processed" / "clean_orders.csv"


def run():
  REJECTS_FILE.parent.mkdir(parents=True, exist_ok=True)
  CLEAN_FILE.parent.mkdir(parents=True, exist_ok=True)

  create_database()
  create_table()

  seen = np.array([], dtype="uint64")
  rows_read = 0
  rows_rejected = 0
  rows_loaded = 0
  first_chunk = True

  for chunk in read_chunks():
    clean, rejects = validate_chunk(chunk, seen)
    seen = np.concatenate([seen, hash_ids(chunk)])

    rejects.to_csv(REJECTS_FILE, mode="w" if first_chunk else "a", header=first_chunk, index=False)

    clean = transform_chunk(clean)
    clean.to_csv(CLEAN_FILE, mode="w" if first_chunk else "a", header=first_chunk, index=False)
    first_chunk = False
    rows_loaded += load_chunk(clean)

    rows_read += len(chunk)
    rows_rejected += len(rejects)

  logger.info(f"Read: {rows_read:,} | Rejected: {rows_rejected:,} | Loaded: {rows_loaded:,}")

  if rows_read != rows_rejected + rows_loaded:
    raise RuntimeError("Reconciliation failed: read is not rejected + loaded")


if __name__ == "__main__":
  run()