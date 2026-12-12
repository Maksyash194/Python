import time
from selenium import webdriver
from selenium.webdriver.common.by import By

def test_yougile_login():
    driver = webdriver.Chrome()
    driver.maximize_window()
    # Открытие страницы авторизации
    driver.get("https://ru.yougile.com/team/")
    time.sleep(5)

# Ввести логин в поле Email autocomplete="email"
    driver.find_element(
        By.CSS_SELECTOR, "[autocomplete='email']").send_keys(
        "sky-best-student@yandex.ru")
    time.sleep(2)
# autocomplete="current-password"
    driver.find_element(
        By.CSS_SELECTOR, "[autocomplete='current-password']").send_keys(
        "Sky_Pro1")
    time.sleep(2)
# Нажать кнопку Войти [role="button"] 
    driver.find_element(
    By.CSS_SELECTOR, "[role='button']").click()
    time.sleep(5)


# placeholder="Отображаемое имя…" Sky_Pro
    driver.get("https://ru.yougile.com/team/settings-account")
    time.sleep(3)
    user_name = driver.find_element(By.CSS_SELECTOR, placeholder="['Отображаемое имя…']")
    assert user_name.is_displayed()
    assert user_name.get_attribute("value") == "Sky_Pro"