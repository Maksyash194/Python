import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from calculator_page import PagesCalculator

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_calculator(delay_seconds,text, delay_input, button_num_submit, button_action_submit, button_rez_submit):
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
    driver.wait.until(EC.presence_of_element_located(delay_input))
    driver.find_element(delay_input).clear()
    driver.find_element(delay_input).send_keys(delay_seconds)
    driver.find_element(button_num_submit).click()
    driver.find_element(button_action_submit).click()
    driver.find_element(button_rez_submit).click()
    driver.wait_45.until(EC.text_to_be_present_in_element(text))
    