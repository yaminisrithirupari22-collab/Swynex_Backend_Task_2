Swynex Backend Internship – Task 03

Project Title

Add Authorization and Validation

Objective

To implement role-based authorization and server-side quantity validation for a simulated inventory API.

Tools Used

- Python
- VS Code
- Unittest

Authorization

- Owner: Allowed
- Agent: Allowed
- Requester: Denied

Validation

- Quantity must be an integer.
- Negative quantities are rejected.
- Empty or invalid quantities are rejected.

Input Files

- practice-data.csv
- mock-input.json
- data-dictionary.csv
- validation-template.csv

All input data is synthetic practice data.

Testing

Permission and quantity validation tests were executed using Python Unittest.

Seven tests passed successfully.

Evidence

Test execution screenshot is saved in the output folder as "test-results.png".
Validation results are recorded in "output/validation.csv".

Limitations

This is a local practice project. It does not connect to a real database or production API.

Conclusion

Role-based authorization and server-side quantity validation were implemented and tested successfully.