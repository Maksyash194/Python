from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ShopPage:

     input_login_str = (By.ID, "user-name")
     input_password = (By.ID, "password")
     login_button_str = (By.ID, "login-button")
     Backpack = (By.ID, "add-to-cart-sauce-labs-backpack" )
     Shirt = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
     Onesie = (By.ID, "add-to-cart-sauce-labs-onesie")
     cart_link = (By.ID, "shopping_cart_container")
     checkout = (By.ID, "checkout")
     first_name= (By.ID, "first-name")
     last_name= (By.ID, "last-name")
     postal_code= (By.ID, "postal-code")
     Profile = (By.ID, "continue")
     total = (By.CSS_SELECTOR, ".summary_total_label")

     def __init__(self, driver, url):
            self.driver = driver
            self.url = url
            self.wait = WebDriverWait(self.driver, 20)
            self.wait_60 = WebDriverWait(self.driver, 60)
            
     def open(self):
        
          self.driver.get("https://www.saucedemo.com/")

     def login(self):

          self.driver.find_element(
              *self.input_login_str).send_keys("standard_user")

          self.driver.find_element(
              *self.input_password).send_keys("secret_sauce")

          self.driver.find_element(
              *self.login_button_str).click()
    
     def add_to_cart(self, product_id):
        
        locator = (
            By.ID, f"add-to-cart-{product_id}")
        
        self.wait.until(
            EC.element_to_be_clickable(locator)).click()
        
     def open_cart(self):
        
        self.driver.find_element(
            *self.cart_link).click()

        self.driver.find_element(
            *self.checkout).click()

     def form(self, first_name, last_name, postal_code):
        
        self.driver.find_element(
            *self.first_name).send_keys("Максим")

        self.driver.find_element(
            *self.last_name).send_keys("Малинин")

        self.driver.find_element(
            *self.postal_code).send_keys("454079")

     def Continue(self):

        self.driver.find_element(
            *self.Profile).click()

     def get_total_price(self):

          total_element = self.wait.until(
        EC.visibility_of_element_located(self.total))
          
          return total_element.text