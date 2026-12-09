from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PagesCalculator:
        
        delay_input = (By.CSS_SELECTOR, "#delay")
        num_submit = (By.XPATH, f"//span[text()='{"number"}']")
        action_submit = (By.XPATH, "//span[text() = '+']")
        result_submit = (By.XPATH, "//span[text() = '=']")
        result = (By.CSS_SELECTOR, ".screen")

        def __init__(self, driver, url):
            self.driver = driver
            self.url = url
            self.wait = WebDriverWait(self.driver, 30)
            self.wait_60 = WebDriverWait(self.driver, 60)

        def open_pages(self):
            self.driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

        def delay (self, delay_seconds):
            self.driver.find_element(
                 *self.delay_input).clear()
            self.driver.find_element(
                 *self.delay_input).send_keys()

        def num(self, number):
            self.num_submit = (
                 By.XPATH, f"//span[text()='{number}']")
            self.driver.find_element(*self.num_submit).click()

        def action (self):
            self.driver.find_element(
                 *self.action_submit).click()

        def total (self):   
            self.driver.find_element(
                 *self.result_submit).click()

        def end(self, text):
            
            return self.wait_60.until(
                 EC.text_to_be_present_in_element(self.result, text))  