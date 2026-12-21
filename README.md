# SWYNEX Invoice Parser

## 1. Project Overview

The Invoice Parser is a Python-based project that reads invoice records from a CSV file, validates the data, converts values into appropriate data types, and separates valid and invalid records.

This project was developed as part of the SWYNEX Python Developer Internship task.

## 2. Technologies Used

- Python 3.13.3
- Visual Studio Code
- CSV module
- pathlib module
- datetime module

## 3. Project Structure

```text
SWYNEX_Invoice_Parser/
│
├── input/
│   ├── practice-data.csv
│   └── data-working.csv
│
├── output/
│   ├── parsed-output.csv
│   └── error-log.txt
│
├── tests/
│   └── validation-results.csv
│
├── parser.py
├── assumptions.md
└── README.md
```

## 4. Features

- Reads invoice records from CSV files.
- Validates required fields.
- Checks date formats.
- Validates numeric fields.
- Converts CSV values into appropriate Python data types.
- Saves valid records into an output CSV file.
- Logs invalid records in an error log.

## 5. How to Run the Project

### Step 1: Install Python

Make sure Python is installed.

Check the version:

```bash
python --version
```

### Step 2: Open the Project Folder

Open the project folder in Visual Studio Code.

### Step 3: Run the Parser

Open the VS Code terminal and execute:

```bash
python parser.py
```

### Step 4: Check the Output

Open the output folder.

- `parsed-output.csv` contains valid invoice records.
- `error-log.txt` contains validation errors.

## 6. Testing

The parser was tested using:

1. Normal input containing valid invoice records.
2. Invalid input containing a non-numeric quantity.
3. Missing input file scenario (to be tested).

## 7. Sample Test Result

A test record with `abc` in the quantity field was added.

Expected result: The parser should identify the invalid quantity and record the error in `error-log.txt`.

## 8. Assumptions and Limitations

Refer to `assumptions.md` for detailed validation rules, assumptions, and limitations.

## 9. Conclusion

The project successfully demonstrates CSV reading, data validation, type conversion, error handling, and output generation using Python.