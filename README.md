# Algohire QA Engineer Take-home Assessment

Python-first QA assessment project with API, SQL and Playwright testing evidence.

## Scope
- Product understanding: `product/product-brief.md`
- Exploratory testing: `exploratory/` session charters and evidence log templates
- Website test design: `test-cases/test-cases.csv` (35 cases, required layer counts)
- API testing: Python `requests` tests in `api/`
- SQL verification: PostgreSQL schema, sample data and required queries in `sql/`
- Bug reports: `report/bug_report.md` (2 API issues documented)
- Strategy: `report/test_stratagy`
- Assessment report: `report/report.pdf`
- Browser automation bonus: Playwright + pytest in `automation/`

## Setup (Windows / PyCharm)
Use your existing project `.venv` interpreter. In PyCharm Terminal:
```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
```

Run API tests:
```bash
python -m pytest api -v
```

Run UI automation:
```bash
python -m pytest automation/tests -v
```

## Important honesty/evidence rules
- `NOT RUN` means not yet executed. Do not change it to PASS/FAIL until you run the test.
- Two API issues were reproduced and documented in `report/bug_report.md`.
- Exploratory logs are blank templates. Record your own actions, observations, timestamps and screenshots.
- Use fictional test data only. Do not commit credentials, tokens, real personal data, or `.env`.
- The assessment environment is shared and resets; keep API request volume low.
- Check locators and current app behaviour against the live site before relying on them.
- The assessment PDF asks for 3 exploratory sessions of 45–60 minutes; a 5-hour deadline is shorter than the expected effort. Prioritise complete evidence over fabricated results.

## Environment record
Fill `evidence/environment.txt` with the browser, OS, device, date and time you actually used.

## API credentials
The Restful-booker API test creates a temporary token at runtime. It is not stored in the repository. The API host is configurable with `RESTFUL_BOOKER_URL`.

## Execution Status

- Python API tests: PASS
- SQL schema and queries: Executed successfully
- API data validation checks: Completed
- UI automation: 3 tests PASSED
- Bug reports: 2 API issues reproduced and documented