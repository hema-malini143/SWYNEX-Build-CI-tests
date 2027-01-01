 Automated Test Cases

 Objective

To verify the Python validation program using automated tests.

 Test Cases

| Test ID | Test Case | Expected Result |
|---|---|---|
| T01 | Normal input | Validation succeeds |
| T02 | Empty input | Empty input is handled |
| T03 | Negative duration | Invalid duration is rejected |

 Test Execution

Command:
`py -m pytest -v`

 Test Results

- Total test cases: 3
- Passed: 3
- Failed: 0

 Conclusion

All three automated test cases passed successfully.