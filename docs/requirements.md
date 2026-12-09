# Requirements

## Functional
- FR1   : Read the input CSV in chunks
- FR2   : Apply 8 rules: duplicate Order ID, invalid email, invalid date,
          null category, negative quantity, invalid price, missing state,
          name over 30 characters
- FR3   : Write rejected rows to a CSV with a Reject_Reason column
- FR3.1 : Write the clean, transformed rows to data/processed/clean_orders.csv
- FR4   : Add Order_Amount (quantity x price) and Customer_Segment
          (Premium >= 50000, Gold >= 20000, Silver >= 5000, else Standard)
- FR5   : Load clean rows into MySQL
- FR6   : Print a reconciliation where read = rejected + loaded
- FR7   : Detect duplicate Order IDs across chunks; the first occurrence is kept
- FR8   : Convert Unit_Price to numeric, Quantity to integer and Order_Date to date befocre loading
- FR9   : Write rejected rows, with the reason, to data/rejects/rejects.csv
- FR10  : Stop the run with an error if rows read is not rejected plus clean
- FR11  : Load clean rows into MySQL in batches of 10,000
- FR12  : Running the pipeline again must not create duplicate rows in the table
- FR13  : Write the clean, transformed rows to data/processed/clean_orders.csv

## Non-functional
- NFR1: No secrets in Git; DB settings are read from .env
- NFR2: Memory use does not grow with file size

## Assumptions
- A category of "-" counts as null
- A name of exactly 30 characters is valid
- A state column is added to the table

## Acceptance criteria
- At 1M rows: rejected = 85,000 and loaded = 915,000 (see expected_counts.json)