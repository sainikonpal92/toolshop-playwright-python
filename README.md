# Toolshop Playwright Python Framework

![Playwright E2E Tests](https://github.com/sainikonpal92/toolshop-playwright-python/actions/workflows/run_tests.yml/badge.svg)

End-to-end UI and API test automation framework for the Toolshop demo store
(practicesoftwaretesting.com), built with Python, Playwright and Pytest.
On every push, GitHub Actions starts the application in Docker and runs the full suite against it.

## Key features

- Page Object Model: locators and page actions live in `pages/`, tests in `tests/`
- Hybrid API + UI testing: test users are created through the API before UI tests run
- Network mocking: `page.route` fakes a server error to test failure handling
- Data-driven tests: inputs come from `data/test_data.json` with `pytest.mark.parametrize`
- Configurable environments: the target site is set with `BASE_URL` and `API_URL`
- Parallel execution with `pytest-xdist`
- Automatic failure screenshots attached to Allure results
- CI pipeline: GitHub Actions runs the application in Docker and tests it on every push

## Test coverage (13 tests)

| Area | What is tested |
|---|---|
| Login | Valid login, wrong password, unknown user, field validation |
| Search and filter | Search results, no-results message, category filter, price sorting |
| Cart and checkout | Cart totals after quantity change, full purchase journey |
| Error handling | Home page behaviour when the products API returns a 500 error |

## How to run

```
pip install -r requirements.txt
playwright install
pytest -n 3
```

Useful options: `pytest --headed` shows the browser, `pytest -m smoke` runs only the quick critical tests.

By default the tests run against the public demo site. To point them at another
environment, set `BASE_URL` and `API_URL` before running.

## Project structure

```
api/         API helpers (user registration)
data/        Test data
pages/       Page objects
tests/       Test files
conftest.py  Shared fixtures and failure screenshots
settings.py  Environment URLs
```