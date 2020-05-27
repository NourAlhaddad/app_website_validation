# Website Validation Automation Framework

A modular Selenium and pytest framework for validating the structure, content, navigation, links, and responsive behavior of public websites.

## Technology stack

- Python 3.10+
- Selenium WebDriver
- Playwright for Python
- pytest-playwright
- pytest
- pytest-html

## Project structure

```text
website_validation_tests/
├── components/       Reusable header, navigation, and footer components
├── config/           Central environment-backed settings
├── pages/            Page objects and reusable Selenium actions
├── test_data/        Website-specific expected values
├── tests/            pytest suites and shared fixtures
├── utils/            Browser, logging, wait, reporting, and screenshot helpers
├── reports/          Generated HTML reports
├── screenshots/      Failure screenshots
├── logs/             Execution logs
├── .github/workflows/tests.yml
├── .env.example
├── pytest.ini
├── requirements.txt
└── run_tests.py
```

## Prerequisites

- Python 3.10 or newer
- Chrome or Firefox
- Internet access to the target website

Selenium Manager normally resolves compatible browser drivers. A browser must still be installed locally.

Playwright browser binaries are installed separately with `python -m playwright install`.

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m playwright install chromium firefox webkit
```

Copy `.env.example` to `.env` if desired and adjust values. Environment variables are read by `config/settings.py`.

## Configuration

| Setting | Default | Description |
|---|---|---|
| `BASE_URL` | `https://globalnews.ca/` | Website under test |
| `BROWSER` | `chrome` | `chrome` or `firefox` |
| `HEADLESS` | `false` | Run without a visible browser |
| `IMPLICIT_WAIT` | `0` | Selenium implicit wait; explicit waits are preferred |
| `EXPLICIT_WAIT` | `15` | Default explicit wait |
| `DEFAULT_TIMEOUT` | `15` | Default page operation timeout |
| `SCREENSHOT_ON_FAILURE` | `true` | Capture a screenshot after failed tests |
| `LOG_LEVEL` | `INFO` | DEBUG, INFO, WARNING, or ERROR |
| `REPORT_PATH` | `reports/report.html` | HTML report destination |
| `EXCLUDE_EXTERNAL_LINKS` | `true` | Validate only links on the target domain |
| `PLAYWRIGHT_BROWSER` | `chromium` | Default Playwright browser |
| `PLAYWRIGHT_HEADLESS` | `true` | Default Playwright headless setting |

Website-specific data is stored in `test_data/test_data.json`.

## Running tests

```bash
pytest
pytest -v
pytest -m smoke
pytest -m sanity
pytest -m regression
pytest --headless
pytest --browser firefox
pytest --browser chrome --headless
python run_tests.py
```

### Selenium and Playwright engine selection

The project supports independent engine runs and combined runs:

```bash
pytest --engine=selenium
pytest --engine=selenium --browser firefox
pytest --engine=playwright --browser chromium
pytest --engine=playwright --browser firefox
pytest --engine=playwright --browser webkit
pytest --engine=all --browser chromium
```

Legacy Selenium browser values remain supported:

- `--browser chromium` maps to Selenium Chrome.
- `--browser firefox` is used by both engines.

`--headed` uses headed Playwright mode. `--headless` remains available for Selenium and Playwright.

Install only required Playwright browsers or all supported browsers:

```bash
python -m playwright install chromium
python -m playwright install firefox
python -m playwright install webkit
python -m playwright install chromium firefox webkit
```

Playwright tests are located in `tests/test_playwright_*.py`. They cover homepage structure, content,
navigation, internal links, responsive/mobile viewport behavior, image metadata, basic accessibility,
console/network monitoring, screenshots, and browser compatibility.

The HTML report is generated in `reports/report.html`.

## Markers

- `smoke`: Critical website-load checks
- `sanity`: Fast homepage checks
- `regression`: Navigation, content, links, footer, and responsive checks
- `playwright`: Playwright-only tests
- `selenium`: Selenium-only tests
- `responsive`: Responsive viewport checks
- `accessibility`: Basic accessibility checks
- `browser_compatibility`: Cross-browser checks

## Browser and reporting behavior

- WebDriver lifecycle is managed by a pytest fixture.
- Selenium explicit waits are centralized in `BasePage`.
- Failed tests capture screenshots in `screenshots/`.
- Execution messages are written to the console and `logs/test.log`.
- `pytest-html` creates a self-contained report.

## Adding coverage

1. Add page-specific locators and interactions to a class in `pages/`.
2. Use `BasePage` helpers instead of placing assertions in page objects.
3. Reuse components in `components/` for common UI areas.
4. Add assertions to a focused test file in `tests/`.
5. Add website-specific expectations to `test_data/test_data.json`.

## CI/CD

`.github/workflows/tests.yml` installs dependencies, runs Chrome in headless mode, and uploads reports, screenshots, and logs as workflow artifacts.

## Troubleshooting

- **Browser not found:** install Chrome or Firefox.
- **Target returns a challenge page:** website restrictions or bot protection may prevent Selenium validation.
- **A selector is missing:** update the relevant page-object locator list for the target website.
- **Certificate or proxy errors:** configure the environment's browser/proxy settings before running CI or locally.
