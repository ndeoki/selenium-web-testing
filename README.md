# Selenium Web Automation Test Suite

An automated browser-testing suite built with Selenium, Python, and pytest. It automates a real web form, exercising form inputs, dropdowns, checkboxes, and submission, and verifies the results using explicit waits for reliable, non-flaky tests.

## Overview

This project demonstrates end-to-end UI automation: driving a Chrome browser through realistic user interactions and asserting on the resulting page state. Tests are structured with pytest, using a fixture to launch and tear down the browser for each test, and explicit waits to synchronize with page changes rather than relying on fixed delays.

## What It Tests

- **Text input**: entering text, submitting the form, and verifying the confirmation message
- **Field state**: confirming inputs start empty and hold the values entered
- **Password input**: entering and verifying secured field values
- **Dropdowns**: selecting an option and confirming the selection registered
- **Checkboxes**: verifying state before and after interaction
- **Form submission and navigation**: confirming the URL changes correctly after submitting

## Tools & Techniques

- **Selenium WebDriver** for browser automation (Chrome)
- **pytest** for the test framework, using a fixture for browser setup and teardown
- **Explicit waits** (`WebDriverWait` with `expected_conditions`) to handle timing reliably and avoid flaky tests
- **Multiple locator strategies** (by ID, name, and CSS selector) for robust element selection

## Running the Tests

```bash
# Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the suite
pytest -v
```

> Requires Google Chrome installed. Selenium 4 automatically manages the matching browser driver.

## Continuous Integration

A GitHub Actions workflow (`.github/workflows/tests.yml`) runs the suite automatically on every push, executing the browser in headless mode in a clean environment.