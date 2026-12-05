from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ShopPage:
    def __init__(self, driver):
            self.driver = driver
            self.wait = WebDriverWait(self.driver, 20)

    def open_page_shop(self):
        self.driver.get("https://www.saucedemo.com/")

    def authorize_in_shop(self, username, password):
        input_login_str = self.wait.until(
             EC.visibility_of_element_located(self.input_login))
        input_password_str = self.wait.until(
             EC.visibility_of_element_located(self.input_password))
        login_button_str = self.wait.until(
             EC.visibility_of_element_located(self.button_login))
    
    def add_product_basket(self):
        self.wait.until(
             EC.element_to_be_clickable(self.add_Sauce_Labs_Backpack))
        self.wait.until(
             EC.element_to_be_clickable(self.add_Sauce_Labs_Bolt_T_Shirt))
        self.wait.until(
             EC.element_to_be_clickable(self.add_Sauce_Labs_Onesie))
        
    def basket_shop(self):
        cart_link = self.wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".shopping_cart_container a")))
        checkout_btn = self.wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".checkout_button")))

    def basket_autorization_string_shop(self):
        first_name = self.wait.until(
             EC.visibility_of_element_located
        ((By.ID, "first-name")))

        last_name = self.wait.until(
             EC.visibility_of_element_located
        ((By.ID, "last-name")))

        postal_code = self.wait.until
        (EC.visibility_of_element_located
        ((By.ID, "postal-code")))

        continue_btn = self.wait.until
        (EC.element_to_be_clickable
        ((By.ID, "continue")))

    def rezult_total(self):
        total_element = self.wait.until
        return total_element.text