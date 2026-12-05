from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ShopPage:
    def __init__(self, driver, url_shop):
            self.driver = driver
            self.url_shop = url_shop
            self.wait = WebDriverWait(self.driver, 20)
    driver = webdriver.Firefox()
    input_login = (By.ID, "user-name")
    input_password = (By.ID, "password")
    button_login = (By.ID, "login_button")
    add_Sauce_Labs_Backpack = (By.ID, "add-to-cart-sauce-labs-backpack")
    add_Sauce_Labs_Bolt_T_Shirt = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
    add_Sauce_Labs_Onesie = (By.ID, "add-to-cart-sauce-labs-onesie")
    

    def open_page_shop(self):
        self.driver.get("https://www.saucedemo.com/")

    def authorize_in_shop(self):
        input_login_str = self.wait.until
        (EC.visibility_of_element_located(self.input_login))
        input_login_str.send_keys("standard_user")

        input_password_str = self.wait.until
        (EC.visibility_of_element_located(self.input_password))
        input_password_str.send_keys("secret_sauce")

        login_button_str = self.wait.until
        (EC.visibility_of_element_located(self.button_login))
        login_button_str.click()

    def add_product_basket(self):
        self.wait.until
        (EC.element_to_be_clickable(self.add_Sauce_Labs_Backpack)).click()
        self.wait.until
        (EC.element_to_be_clickable(self.add_Sauce_Labs_Bolt_T_Shirt)).click()
        self.wait.until
        (EC.element_to_be_clickable(self.add_Sauce_Labs_Onesie)).click()

    def basket_shop(self):
        cart_link = self.wait.until(EC.element_to_be_clickable
                                    ((By.CSS_SELECTOR, ".shopping_cart_container a")))
        cart_link.click()

        checkout_btn = self.wait.until(EC.element_to_be_clickable
                                       ((By.CSS_SELECTOR, ".checkout_button")))
        checkout_btn.click()

    def basket_autorization_string_shop(self):
        first_name = self.wait.until(EC.visibility_of_element_located
                                     ((By.ID, "first-name")))
        first_name.send_keys("Максим")  # Твое имя

        last_name = self.driver.find_element(By.ID, "last-name")
        last_name.send_keys("Малинин")  # Твоя фамилия

        postal_code = self.driver.find_element(By.ID, "postal-code")
        postal_code.send_keys("454079")  # Твой почтовый индекс

        continue_btn = self.wait.until(EC.element_to_be_clickable
                                       ((By.ID, "continue")))
        continue_btn.click()

    def rezult_total(self):
        total_element = self.wait.until(EC.visibility_of_element_located
                                        ((By.CSS_SELECTOR, ".summary_total_label")))
        return total_element.text