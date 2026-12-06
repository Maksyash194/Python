from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ShopPage:
    def __init__(self, driver):
            self.driver = driver
            self.wait = WebDriverWait(self.driver, 20)

    def page_open(self):
        self.driver.get("https://www.saucedemo.com/")

    def page_login(self, username, password):
        self.input_login_str = self.wait.until(
             EC.visibility_of_element_located(self.input_login))
        self.input_password_str = self.wait.until(
             EC.visibility_of_element_located(self.input_password))
        self.login_button_str = self.wait.until(
             EC.visibility_of_element_located(self.button_login))
    
    def page_add_to_cart(self):
        self.wait.until(
             EC.element_to_be_clickable(self.add_Sauce_Labs_Backpack))
        self.wait.until(
             EC.element_to_be_clickable(self.add_Sauce_Labs_Bolt_T_Shirt))
        self.wait.until(
             EC.element_to_be_clickable(self.add_Sauce_Labs_Onesie))
        
    def page_open_cart(self):
        self.cart_link = self.wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".shopping_cart_container a")))
        self.checkout_btn = self.wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".checkout_button")))

    def page_auth(self):
        self.first_name = self.wait.until(
             EC.visibility_of_element_located
        ((By.ID, "first-name"))).send_keys("Максим")

        self.last_name = self.wait.until(
             EC.visibility_of_element_located
        ((By.ID, "last-name"))).send_keys("Малинин")

        self.postal_code = self.wait.until(
             EC.visibility_of_element_located)((
             By.ID, "postal-code")).send_keys("454079")

        self.continue_btn = self.wait.until(
          EC.element_to_be_clickable((By.ID, "continue"))).click()

    def page_result(self):
        total_element = self.wait.until
        return total_element.text