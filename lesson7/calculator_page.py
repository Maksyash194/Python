from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PagesCalculator:
    def __init__(self, driver, url):
            self.driver = driver
            self.url = url
            self.wait = WebDriverWait(self.driver, 30)
            self.wait_45 = WebDriverWait(self.driver, 45)
            self.delay_input = (By.CSS_SELECTOR, "#delay")
            self.button_num_submit = (By.XPATH, "//span[text()='.format(num_submit)']")
            self.button_action_submit = (By.XPATH, "// span[text() = action]")
            self.button_rez_submit = (By.XPATH, "//span[@class = 'btn btn-outline-warning']")
            self.result_screen = (By.CSS_SELECTOR, ".screen")

    def open_pages(self):
        self.driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

    def setting_delay (self, delay_seconds):
        self.wait.until(EC.presence_of_element_located(self.delay_input))

    def setting_button_num_submit (self, num_submit):
        self.driver.find_element(*self.button_num_submit).click()

    def setting_button_action_submit (self, action_submit):
        self.driver.find_element(*self.button_action_submit).click()

    def setting_button_rez_submit (self):
        self.driver.find_element(*self.button_rez_submit).click()

    def wait_for_result(self, text):
        self.wait_45.until(EC.text_to_be_present_in_element(self.SCREEN, text))