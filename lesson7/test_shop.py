import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from shop_page import ShopPage

@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_shop_total(driver):
    page = ShopPage(driver, 
    url="https://www.saucedemo.com/")
    page.open()
    page.login()
    page.add_to_cart("sauce-labs-backpack")
    page.add_to_cart("sauce-labs-bolt-t-shirt")
    page.add_to_cart("sauce-labs-onesie")
    page.open_cart()
    page.form("Максим", "Малинин", "454079")
    page.Continue()
    
    total = page.get_total_price()
    assert total == "Total: $58.29", f"Ожидали $58.29, получено '{total}'"