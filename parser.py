
import csv
from pathlib import Path
from datetime import date

# Define input and output file paths
INPUT_FILE = Path("input/data-working.csv")
OUTPUT_FILE = Path("output/parsed-output.csv")
ERROR_FILE = Path("output/error-log.txt")

# Expected CSV columns
EXPECTED_COLUMNS = [
    "invoice_id",
    "date",
    "customer_code",
    "quantity",
    "unit_price",
    "tax_rate"
]


def read_invoices():
    """Read invoice records from the input CSV file."""
    with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != EXPECTED_COLUMNS:
            raise ValueError("CSV headers do not match expected columns")

        return list(reader)


def validate_invoice(row):
    """Validate an individual invoice record."""
    errors = []

    for field in EXPECTED_COLUMNS:
        if row.get(field) is None or not row[field].strip():
            errors.append(f"Missing {field}")

    if errors:
        return errors

    try:
        date.fromisoformat(row["date"])
    except ValueError:
        errors.append("Invalid date format")

    try:
        quantity = int(row["quantity"])
        if quantity < 0:
            errors.append("Quantity cannot be negative")
    except ValueError:
        errors.append("Invalid quantity")

    try:
        price = float(row["unit_price"])
        if price < 0:
            errors.append("Unit price cannot be negative")
    except ValueError:
        errors.append("Invalid unit price")

    try:
        tax = float(row["tax_rate"])
        if tax < 0:
            errors.append("Tax rate cannot be negative")
    except ValueError:
        errors.append("Invalid tax rate")

    return errors


def convert_invoice(row):
    """Convert CSV text values into appropriate Python types."""
    return {
        "invoice_id": row["invoice_id"],
        "date": row["date"],
        "customer_code": row["customer_code"],
        "quantity": int(row["quantity"]),
        "unit_price": float(row["unit_price"]),
        "tax_rate": float(row["tax_rate"])
    }


def main():
    """Run the invoice parsing process."""

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    valid_invoices = []
    error_messages = []

    try:
        invoices = read_invoices()

        for row_number, row in enumerate(invoices, start=2):
            errors = validate_invoice(row)

            if errors:
                error_messages.append(
                    f"Row {row_number}: {', '.join(errors)}"
                )
            else:
                valid_invoices.append(convert_invoice(row))

        # Write valid records
        with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=EXPECTED_COLUMNS)
            writer.writeheader()
            writer.writerows(valid_invoices)

        # Write error log
        with open(ERROR_FILE, "w", encoding="utf-8") as file:
            if error_messages:
                file.write("\n".join(error_messages))
            else:
                file.write("No errors found.\n")

        print("Invoice Parser Completed!")
        print(f"Total records: {len(invoices)}")
        print(f"Valid records: {len(valid_invoices)}")
        print(f"Invalid records: {len(error_messages)}")

    except FileNotFoundError:
        print(f"Error: Input file not found: {INPUT_FILE}")

    except (ValueError, KeyError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
