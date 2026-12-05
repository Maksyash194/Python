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

def test_calculator(self, delay_seconds,text):
    self.driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
    self.wait.until(EC.presence_of_element_located(self.delay_input))
    self.driver.find_element(self.delay_input).clear()
    self.driver.find_element(self.delay_input).send_keys(delay_seconds)
    self.driver.find_element(self.button_num_submit).click()
    self.driver.find_element(self.button_action_submit).click()
    self.driver.find_element(self.button_rez_submit).click()
    self.wait_45.until(EC.text_to_be_present_in_element(self.SCREEN, text))
    