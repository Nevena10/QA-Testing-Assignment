from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
import pytest

def test_login_successful():
    driver = Chrome()
    driver.get("https://the-internet.herokuapp.com/login") 
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!") 
    driver.find_element(By.CSS_SELECTOR, "button").click() 

    assert "You logged into a secure area!" in driver.find_element(By.ID, "flash").text

    driver.quit() 

