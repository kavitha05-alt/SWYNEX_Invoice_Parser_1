# Assumptions – Invoice Parser

## 1. Project Purpose
This project reads invoice data from a CSV file, validates the records, converts values into appropriate data types, and separates valid and invalid records.

## 2. Input Data
- Input file: `input/data-working.csv`
- Original sample file: `input/practice-data.csv`
- The dataset contains synthetic practice invoice records.
- The CSV file must contain the expected six columns.

## 3. Data Type Assumptions

| Field | Data type |
|---|---|
| invoice_id | String |
| date | String |
| customer_code | String |
| quantity | Integer |
| unit_price | Float |
| tax_rate | Float |

## 4. Validation Rules
- Invoice ID must not be empty.
- Date must follow a valid ISO date format.
- Customer code must not be empty.
- Quantity must be an integer and cannot be negative.
- Unit price must be numeric and cannot be negative.
- Tax rate must be numeric and cannot be negative.
- A tax rate of zero is considered valid.

## 5. Output Files
- `output/parsed-output.csv`: Stores valid invoice records.
- `output/error-log.txt`: Stores validation errors.

## 6. Limitations
- The parser works with CSV files only.
- It does not calculate invoice totals.
- It does not verify whether invoice IDs are unique.
- It does not check whether customer codes exist in an external system.
- Business rules beyond the validation rules listed above are not implemented.

## 7. Data Privacy
All invoice records used in this project are synthetic practice data. No real customer information is used.