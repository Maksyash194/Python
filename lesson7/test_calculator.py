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
    delay_input = (By.CSS_SELECTOR, "#delay")
    button_num_submit = (By.XPATH, "// span[text() = num]")
    button_action_submit = (By.XPATH, "// span[text() = action]")
    button_rez_submit = (By.XPATH, "//span[@class = 'btn btn-outline-warning']")
    result_screen = (By.CSS_SELECTOR, ".screen")
    driver = webdriver.Chrome()

    def open_pages(self):
        self.driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

    def setting_delay (self, delay_seconds):
        self.wait.until(EC.presence_of_element_located(self.delay_input))
        self.driver.find_element(self.delay_input).clear()
        self.driver.find_element(self.delay_input).send_keys(delay_seconds)

    def setting_button_num_submit (self, num_submit):
        self.driver.find_element(self.button_num_submit).click()

    def setting_button_action_submit (self, action_submit):
        self.driver.find_element(self.button_action_submit).click()

    def setting_button_rez_submit (self):
        self.driver.find_element(self.button_rez_submit).click()

    def end_result_screen(self):
        rezult = self.wait_45.until(EC.presence_of_element_located(self.result_screen), "15")