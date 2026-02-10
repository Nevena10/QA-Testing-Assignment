from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By 
import pytest
import time 

def test_radio_button():
    driver = Chrome()
    driver.get("https://www.selenium.dev/selenium/web/web-form.html") 
    driver.implicitly_wait(1)

    radio_buttons = driver.find_elements(By.XPATH, "//input[@type='radio']")
    print(f"Number of radio buttons is: {len(radio_buttons)}")
    assert len(radio_buttons)  == 2 

    def number_selected(radio_buttons):
        number = 0 
        for button in radio_buttons:
            if button.is_selected():
                number += 1
        return number 
    
    assert number_selected(radio_buttons) == 1
    print(f"On start: ", number_selected(radio_buttons))

    radio_buttons[0].click()
    time.sleep(1)
    assert number_selected (radio_buttons) == 1
    print(f"Click on first button: ", number_selected(radio_buttons)) 

    radio_buttons[1].click()
    time.sleep(1)
    assert number_selected (radio_buttons) == 1
    print(f"Click on second button: ", number_selected(radio_buttons)) 

    driver.quit()

test_radio_button()

