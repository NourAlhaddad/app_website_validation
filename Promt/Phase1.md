PHASE 1 — Upgrade Website Validation Automation Framework to Professional Level
ROLE

Act as a Senior QA Automation Engineer, Python Developer, and Test Automation Architect.

Your task is to analyze, improve, and modernize my existing Website Validation Automation Tests project.

The project currently uses:

Python 3.10+
Selenium WebDriver
Pytest
Page Object Model (POM)
pytest-html for reporting

The current README.md describes a basic framework that validates public website elements, including logos, navigation menus, headlines, and footers.

I want to take this project to a professional, industry-standard level while maintaining its original purpose.

1. FIRST: ANALYZE THE EXISTING PROJECT

Before modifying anything:

Inspect the entire repository.
Understand the current architecture and implementation.
Review all Python files and dependencies.
Identify duplicated code, weak practices, missing features, and architectural problems.
Evaluate the existing Page Object Model implementation.
Review test reliability, browser initialization, waiting strategies, and reporting.
Identify potential scalability and maintenance issues.

Do not blindly replace existing code.

Preserve working functionality wherever possible.

2. IMPROVE THE PROJECT ARCHITECTURE

Organize the framework using clean, modular, maintainable architecture.

Consider this target structure:

text
website_validation_tests/
│
├── tests/
│   ├── conftest.py
│   ├── test_homepage.py
│   ├── test_navigation.py
│   ├── test_footer.py
│   ├── test_content.py
│   └── test_links.py
│
├── pages/
│   ├── base_page.py
│   └── home_page.py
│
├── components/
│   ├── header.py
│   ├── navigation.py
│   └── footer.py
│
├── utils/
│   ├── browser.py
│   ├── waits.py
│   ├── logger.py
│   ├── screenshots.py
│   └── reporting.py
│
├── config/
│   └── settings.py
│
├── test_data/
│   └── test_data.json
│
├── reports/
│
├── logs/
│
├── screenshots/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── requirements.txt
├── pytest.ini
├── .gitignore
├── .env.example
├── run_tests.py
└── README.md


You may adjust this structure if you identify a better architectural solution.

Avoid unnecessary complexity and excessive abstraction.

3. IMPROVE SELENIUM IMPLEMENTATION

Implement professional Selenium practices:

Use explicit waits instead of relying on implicit waits.
Centralize browser initialization and configuration.
Implement proper browser teardown.
Support Chrome and Firefox where practical.
Support headless execution.
Use reusable browser utilities.
Implement robust element interaction methods.
Handle stale elements and common Selenium exceptions appropriately.
Avoid hardcoded sleep statements.
Use reliable element locators.
Implement screenshot capture when tests fail.

Make browser configuration easy to modify.

4. IMPROVE PAGE OBJECT MODEL

Strengthen the existing Page Object Model.

Requirements:

Keep page-specific locators inside their respective page objects.
Separate page interactions from test assertions.
Create reusable methods in BasePage.
Avoid duplicated Selenium code.
Use clear and descriptive method names.
Keep page objects easy to extend for additional websites.

Create reusable components for common website elements such as headers, navigation menus, and footers.

5. EXPAND WEBSITE VALIDATION TEST COVERAGE

Implement meaningful test cases for public websites.

Include:

Homepage validation
Website loads successfully.
Correct page title.
Main logo is displayed.
Header is visible.
Navigation menu is visible.
Main content is displayed.
Footer is present.
Navigation validation
Navigation items are visible.
Navigation links have valid destinations.
Main navigation elements are clickable.
Content validation
Main headlines are displayed.
Important content sections are present.
Empty or missing content is detected.
Link validation
Collect internal links.
Identify broken links.
Report HTTP errors where validation is possible.
Exclude external links when configured.
Handle redirects appropriately.
UI validation
Important elements are visible.
Elements are not unintentionally overlapping.
Basic responsive checks for desktop, tablet, and mobile viewport sizes.

IMPORTANT: Tests must validate actual website behavior and should not rely on assumptions about specific website layouts.

Use configurable locators and website-specific page objects.

6. IMPLEMENT PROFESSIONAL LOGGING

Introduce a centralized logging system.

Requirements:

Console logging.
File logging.
Different log levels: DEBUG, INFO, WARNING, ERROR.
Clear test execution information.
Browser initialization and teardown logs.
Failure details and exception logging.

Store logs in the logs/ directory.

7. IMPROVE TEST REPORTING

Upgrade the reporting functionality.

Use pytest-html and provide:

Test execution summary.
Passed tests.
Failed tests.
Skipped tests.
Execution duration.
Failure details.
Screenshots attached to failed tests where supported.
Clear report organization.

Reports should be generated automatically.

8. IMPROVE PYTEST CONFIGURATION

Configure pytest professionally.

Include:

Useful test markers.
Test discovery configuration.
HTML report generation.
Reusable fixtures.
Automatic screenshot capture on failure.
Configurable execution options.

Support commands such as:

bash
pytest
pytest -m smoke
pytest -m regression
pytest -v
pytest --headless
pytest --browser firefox


Ensure every command is actually implemented and tested before documenting it.

9. ADD CONFIGURATION MANAGEMENT

Centralize all configurable settings.

Examples:

BASE_URL
BROWSER
HEADLESS
IMPLICIT_WAIT
EXPLICIT_WAIT
SCREENSHOT_ON_FAILURE
REPORT_PATH
LOG_LEVEL
DEFAULT_TIMEOUT

Use environment variables where appropriate.

Provide a .env.example file without real credentials or secrets.

10. ADD CI/CD SUPPORT

Prepare a GitHub Actions workflow.

It should:

Install Python dependencies.
Set up the browser environment.
Execute the test suite.
Generate HTML reports.
Preserve reports as workflow artifacts.
Display test execution results.

Make sure the workflow is practical and compatible with the project.

11. CODE QUALITY REQUIREMENTS

Follow professional Python standards:

PEP 8.
Type hints where appropriate.
Meaningful variable and function names.
Clear docstrings.
Small and reusable functions.
Proper exception handling.
No unnecessary code duplication.
No unused imports.
No hardcoded configuration values.
No unnecessary dependencies.

Keep the implementation simple, clean, and maintainable.

12. UPDATE DOCUMENTATION

Rewrite README.md to reflect the upgraded framework.

Include:

Project overview.
Architecture and folder structure.
Technology stack.
Prerequisites.
Installation instructions.
Configuration instructions.
How to run tests.
Available pytest markers.
Browser configuration.
Headless execution.
Reporting.
Logging.
Screenshot functionality.
CI/CD workflow.
How to add new page objects.
How to create new tests.
Troubleshooting.

Provide accurate commands that match the actual implementation.

13. EXECUTION RULES

Follow these rules throughout the implementation:

Analyze the existing project before making changes.
Do not delete existing functionality without a good reason.
Do not rewrite the entire project unnecessarily.
Implement features incrementally.
Keep the code modular and readable.
Install or update dependencies only when necessary.
Do not introduce unnecessary frameworks or libraries.
Do not create fake test results or placeholder implementations.
Run the tests after implementation.
Fix errors introduced by your changes.
Do not claim a feature works unless you have verified it.
If external website restrictions prevent a test from running, explain the limitation clearly.
14. FINAL DELIVERABLES

At the end of Phase 1, provide:

Improved project architecture.
Refactored Selenium utilities.
Improved Page Object Model.
Expanded test coverage.
Centralized configuration.
Professional logging.
Enhanced HTML reporting.
Automatic failure screenshots.
Pytest markers and command-line options.
GitHub Actions CI/CD workflow.
Updated README.md.
Updated requirements.txt.

Also provide a final summary containing:

What was improved.
Which files were created.
Which files were modified.
Which dependencies were added or removed.
Which tests were executed.
Actual test results.
Known limitations.
Recommended next steps for Phase 2.
FINAL OBJECTIVE

Transform this basic Selenium website validation project into a professional, scalable, reliable, and reusable QA automation framework.

The final result should demonstrate the coding standards, architecture, testing practices, and maintainability expected from a professional QA Automation Engineer.

Prioritize code quality, reliability, simplicity, and real functionality over adding features just for the sake of complexity.

Start by analyzing the repository, then implement Phase 1.