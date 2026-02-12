# Member Cleanup

## Objective
Clean and process member signup data from an excel file.

## What This Script Does
- Standardizes column names
- Formats signup dates
- Normalizes email addresses
- Remove duplicates emails
- Identifies multi-plan users
- Flags low-quality/test records
- Separates clean and quarantine data

## Output Files
- Members_final.csv (Clean Data)
- Quarantine.csv (Low Quality Data)

## Tools Used
- Python 3
- Pandas

## How To Run
```bash
python3 member_cleanup.py