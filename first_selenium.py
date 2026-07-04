from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

# Find the text input field by its name attribute, and type into it
text_box = driver.find_element(By.NAME, "my-text")
text_box.send_keys("Hello Selenium")

time.sleep(2)  # pause to watch it type

# Find the submit button by its CSS selector (a button element) and click it
submit_button = driver.find_element(By.CSS_SELECTOR, "button")
submit_button.click()

time.sleep(2)  # pause to watch the page change

# After submitting, the page shows a confirmation message - read it
message = driver.find_element(By.ID, "message")
print("Message on page:", message.text)

time.sleep(2)
driver.quit()