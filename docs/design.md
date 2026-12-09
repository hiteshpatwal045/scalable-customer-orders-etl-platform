# Design

## Data flow

```
customer_orders_synthetic.csv
        |  read in chunks
        v
  extract --> validate --> transform --> load --> MySQL
                 |
                 v
          rejects csv (with reasons)
```

## Modules

| File | Job |
|---|---|
| config.py | Reads .env; builds the SQLAlchemy database URL and engine |
| logger.py | Console and file logging |
| extract.py | Yields the CSV one chunk at a time |
| validate.py | The 8 rules; returns clean rows and rejects with reasons |
| transform.py | Adds Order_Amount and Customer_Segment |
| load.py | Creates the table and loads in batches |
| pipeline.py | Runs the steps in order and keeps running totals |
| pipeline.py | Runs extract, validate and transform for every chunk, writes rejects, checks the totals |


##  Duplicate Order IDs
Duplicates can span chunks,  so validate_chunk receives the fingerprints (64-bit hashes)
of every Order ID seen so far. The caller adds each chunk's hashes after validating .

## Tests
tests/ holds pytest unit tests: one per validation rule, plus transform checks. Run with: python -m pytest -q

## Load
- Table customer_orders (same columns as the assignment, plus state), primary key order_id
- Loaded in batches of 10,000 rows, one transaction per batch
- INSERT ... ON DUPLICATE KEY UPDATE, so a re-run does not create duplicates