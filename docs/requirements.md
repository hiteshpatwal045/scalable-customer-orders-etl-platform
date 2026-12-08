# Requirements

## Functional
- FR1: Read the input CSV in chunks
- FR2: Apply 8 rules: duplicate Order ID, invalid email, invalid date,
    null category, negative quantity, invalid price, missing state,
    name over 30 characters
- FR3: Write rejects with a Reject_Reason column (all reasons for a row)
- FR4: Convert price, quantity and date types; keep the first duplicate
- FR5: Add Order_Amount (quantity x price) and Customer_Segment
    (Premium >= 50000, Gold >= 20000, Silver >= 5000, else Standard)
- FR6: Load into MySQL customer_orders; a re-run must not create duplicates
- FR7: Reconciliation where read = loaded + rejected
- FR8: Log every run
- FR9: Detect duplicates across chunks
- FR10: Record each run in an etl_run audit table

## Non-functional
- NFR1: - NFR1: No secrets in Git; DB settings are read from .env, whose variable names are documented in the README
- NFR2: Non-zero exit code on failure
- NFR3: A failed batch rolls back
- NFR4: Every validation rule has a unit test
- NFR5: Runs with docker-compose up
- NFR6: 2-space indent, small single-purpose functions
- NFR7: Memory stays flat whatever the file size
- NFR8: Load in batches of about 10k rows
- NFR9: Logs show rows per second for each stage

## Assumptions
- A category of "-" counts as null
- A name of exactly 30 characters is valid
- A state column is added to the table

## Acceptance criteria
1. At 1M rows, rejected = 85,000 and loaded = 915,000 (expected_counts.json)
2. The same holds at 10M rows
3. Two runs in a row give the same table row count
4. Memory depends on the chunk size, not the file size