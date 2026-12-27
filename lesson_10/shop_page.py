from typing import Tuple
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class ShopPage:
    """Класс Интернет-магазина SauceDemo.
    Инкапсулирует локаторы и действия: авторизацию,
    добавление товаров в корзину, оформление заказа и чтение итоговой суммы.
    """

    input_login_str: Tuple[str, str] = (By.ID, "user-name")
    input_password: Tuple[str, str] = (By.ID, "password")
    login_button_str: Tuple[str, str] = (By.ID, "login-button")
    Backpack: Tuple[str, str] = (By.ID, "add-to-cart-sauce-labs-backpack")
    Shirt: Tuple[str, str] = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
    Onesie: Tuple[str, str] = (By.ID, "add-to-cart-sauce-labs-onesie")
    cart_link: Tuple[str, str] = (By.ID, "shopping_cart_container")
    checkout: Tuple[str, str] = (By.ID, "checkout")
    first_name: Tuple[str, str] = (By.ID, "first-name")
    last_name: Tuple[str, str] = (By.ID, "last-name")
    postal_code: Tuple[str, str] = (By.ID, "postal-code")
    Profile: Tuple[str, str] = (By.ID, "continue")
    total: Tuple[str, str] = (By.CSS_SELECTOR, ".summary_total_label")

    def __init__(self, driver: WebDriver, url: str) -> None:
        """Инициализирует Page Object магазина.

        :param driver: экземпляр WebDriver (например, webdriver.Firefox)
        :param url: адрес страницы магазина
        """
        self.driver: WebDriver = driver
        self.url: str = url
        self.wait: WebDriverWait = WebDriverWait(self.driver, 20)
        self.wait_60: WebDriverWait = WebDriverWait(self.driver, 60)

    @allure.step("Открываем страницу магазина")
    def open(self) -> None:
        """Открывает страницу авторизации магазина."""
        self.driver.get("https://www.saucedemo.com/")

    @allure.step("Выполняем авторизацию")
    def login(self) -> None:
        """Авторизуемся пользователем standard_user."""
        self.driver.find_element(
            *self.input_login_str).send_keys("standard_user")

        self.driver.find_element(
            *self.input_password).send_keys("secret_sauce")

        self.driver.find_element(
            *self.login_button_str).click()

    @allure.step("Добавляем товар в корзину: {product_id}")
    def add_to_cart(self, product_id: str) -> None:
        """Добавляем товар в корзину.

        :param product_id: часть id кнопки (например, "sauce-labs-backpack")
        """
        locator: Tuple[str, str] = (
            By.ID, f"add-to-cart-{product_id}")

        self.wait.until(
            EC.element_to_be_clickable(locator)).click()

    @allure.step("Открываем корзину и переходим к оформлению")
    def open_cart(self) -> None:
        """Открываем корзину и оформляем."""
        self.driver.find_element(
            *self.cart_link).click()

        self.driver.find_element(
            *self.checkout).click()

    @allure.step("Заполняем данные получателя")
    def form(self, first_name: str, last_name: str, postal_code: str) -> None:
        """Заполняем форму данных получателя.

        :param first_name: имя получателя
        :param last_name: фамилия получателя
        :param postal_code: почтовый индекс
        """
        self.driver.find_element(
            *self.first_name).send_keys("Максим")

        self.driver.find_element(
            *self.last_name).send_keys("Малинин")

        self.driver.find_element(
            *self.postal_code).send_keys("454079")

    @allure.step("Подтверждаем данные (Continue)")
    def Continue(self) -> None:
        """Нажимаем кнопку «Continue» для перехода к итоговой информации."""
        self.driver.find_element(
            *self.Profile).click()

    @allure.step("Проверяем итоговую сумму заказа")
    def get_total_price(self) -> str:
        """Возвращает текст итоговой суммы заказа.

        :return: строка вида "Total: $58.29"
        :rtype: str
        """
        total_element = self.wait.until(
            EC.visibility_of_element_located(self.total))

        return total_element.text