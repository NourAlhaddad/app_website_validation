
# **Website Validation Automation Tests**

This project contains automated tests for **validating public website content** using **Python, Selenium, and Pytest**.
The tests open a website, verify key elements like logos, menus, headlines, and footer, and generate an HTML report with the results.

---

## **Project Structure**

```
website_validation_tests/
│
├── tests/                  # Test cases
│   └── test_homepage.py
├── pages/                  # Page Object Models
│   ├── base_page.py
│   └── home_page.py
├── utils/                  # Utilities and browser helpers
│   └── browser.py
├── config/                 # Configurations
│   └── settings.py
├── reports/                # Test reports
├── requirements.txt        # Python dependencies
├── pytest.ini              # Pytest configuration
└── run_tests.py            # Entry point for running tests
```

---

## **Prerequisites**

* Python 3.10+ installed
* Chrome browser installed (or adjust browser in `settings.py`)
* Google Chrome WebDriver installed and added to system PATH

---

## **Setup Instructions**

### 1. Clone the repository

```bash
git clone <repository_url>
cd website_validation_tests
```

### 2. Create a Python virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

**On Windows:**

```bash
venv\Scripts\activate
```

**On macOS / Linux:**

```bash
source venv/bin/activate
```

### 4. Upgrade pip (optional but recommended)

```bash
pip install --upgrade pip
```

### 5. Install project dependencies

```bash
pip install -r requirements.txt
```

---

## **Running Tests**

### Run all tests

```bash
python run_tests.py
```

### Run with pytest directly

```bash
pytest
```

### Run a specific test file

```bash
pytest tests/test_homepage.py
```

---

## **Test Reports**

* HTML report is generated in the `reports/` folder:

  ```
  reports/report.html
  ```
* Open in a browser to see detailed test results.

---

## **Configuration**

* Configurable options are in `config/settings.py`:

```python
BASE_URL = "https://globalnews.ca/"
BROWSER = "chrome"
IMPLICIT_WAIT = 10
EXPLICIT_WAIT = 15
```

* You can change `BASE_URL` to test any public website.

---

## **Extending the Project**

* Add new pages in `pages/` following the **Page Object Model**
* Add new tests in `tests/`
* Use `utils/browser.py` helper functions for waits and element checks

---

## **Notes**

* No login or credentials are needed since this is for **public page testing**
* Designed for **easy scalability** for multiple pages and elements
* Fully compatible with **HTML test reports** using `pytest-html`