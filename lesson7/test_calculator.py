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

def test_calculator(driver):
    page = PagesCalculator(driver, 
    url="https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
    page.open_pages()
    page.delay(45)
    page.num("7")
    page.action()
    page.num("8")
    page.total()
    page.delay = driver.find_element(
    By.CSS_SELECTOR, "#delay").send_keys("45")
    assert page.end("15")
    