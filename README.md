Swynex Backend Internship - Task 2

Project Title

Implement Stock CRUD

Objective

To create a stock management system that supports Create, Read, Update and Delete operations.

Input Files

- practice-data.csv
- data-dictionary.csv
- validation-template.csv
- mock-input.json

Technologies Used

- Python
- CSV
- JSON

Features

- Create stock records
- Read stock records
- Update stock quantities
- Delete stock records
- Reject negative stock quantities
- Prevent duplicate SKU entries

Output

Inventory records are stored in JSON format in "output/inventory.json".

Project Type

Synthetic practice project.

How to Run the Project

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

python inventory.py

How to Run Tests

Run:

python -m unittest test_inventory -v

All 6 test cases passed successfully.

Validation Results

Test Case| Expected Result| Actual Result
Normal input| Stock record created| PASS
Missing input file| Missing input handled safely| PASS
Constraint violation| Negative stock rejected| PASS

Total test cases: 6
Passed: 6
Failed: 0

Assumptions

- Stock quantities must not be negative.
- Each stock record must have a unique SKU.
- Input data is provided through the supplied CSV file.

Limitations

- Uses local CSV and JSON files.
- Does not use a database.
- Designed for a synthetic practice inventory project.

Dependencies

No external Python packages are required. The project uses Python standard library modules.