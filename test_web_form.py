import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    chrome_options = Options()
    # Run headless in CI (no visible window); visible locally
    if os.environ.get("CI"):
        chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=chrome_options)
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")
    yield driver
    driver.quit()

def test_page_title(driver):
    """The page should load with the expected title."""
    assert "Web form" in driver.title

def test_text_input(driver):
    """Typing into the text field and submitting shows a confirmation."""
    text_box = driver.find_element(By.NAME, "my-text")
    text_box.send_keys("Hello Selenium")
    submit_button = driver.find_element(By.CSS_SELECTOR, "button")
    submit_button.click()

    # Wait up to 10 seconds for the message element to appear, then grab it
    wait = WebDriverWait(driver, 10)
    message = wait.until(EC.presence_of_element_located((By.ID, "message")))
    assert message.text == "Received!"

def test_text_field_is_empty_initially(driver):
    """The text field should start empty."""
    text_box = driver.find_element(By.NAME, "my-text")
    assert text_box.get_attribute("value") == ""

def test_dropdown_selection(driver):
    """Selecting a dropdown option should register the selection."""
    dropdown = Select(driver.find_element(By.NAME, "my-select"))
    dropdown.select_by_visible_text("Two")
    selected = dropdown.first_selected_option
    assert selected.text == "Two"

def test_password_input(driver):
    """Typing in the the password field"""
    password_string = "Password123"
    password_box = driver.find_element(By.NAME, "my-password")
    password_box.send_keys(password_string)
    assert password_box.get_attribute("value") == password_string

def test_checkbox(driver):
    """Verifying checkbox can be selected"""
    checkbox = driver.find_element(By.ID, "my-check-2")
    assert not checkbox.is_selected()
    checkbox.click()
    assert checkbox.is_selected()

def test_url_check_submit(driver):
    """Verifying URL changes after submitting form"""
    submit_button = driver.find_element(By.CSS_SELECTOR, "button")
    submit_button.click()
    wait = WebDriverWait(driver, 10)
    wait.until(EC.url_contains("submitted"))
    assert "submitted" in driver.current_url