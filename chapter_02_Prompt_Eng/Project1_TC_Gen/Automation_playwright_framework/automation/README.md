# Automation Playwright Framework

This project implements a keyword-driven API automation framework for the RESTful Booker service.

## Structure

- `automation/` - framework source code and test runner.
- `Testcases/` - test case definitions in CSV format.
- `Acceptance_Criteria/` - Gherkin feature files.
- `reports/` - generated HTML report after execution.
- `RICE_POT_prompt.md` - prompt template for framework generation.

## Setup

1. Install Python 3.8+.
2. Install required packages:
   ```bash
   pip install requests
   ```
3. Run tests:
   ```bash
   python automation/run_tests.py
   ```

## Notes

This framework uses a keyword-driven layer for reusable API actions and externalized test data. The report generator produces `reports/report.html` after completion.
