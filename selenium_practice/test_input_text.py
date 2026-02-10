from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
import pytest
import time

def test_input_text():
    driver = Chrome()
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")

    input_field = driver.find_element(By.NAME, "my-text")
    input_field.send_keys("Hello Selenium")

    value_in_field = input_field.get_attribute("value")
    assert value_in_field == "Hello Selenium" 

    time.sleep(3)
    driver.quit()
