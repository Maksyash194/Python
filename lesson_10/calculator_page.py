from typing import List, Tuple
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class PagesCalculator:
    """Содержит локаторы элементов и методы для управления
    калькулятором: ввод задержки, чисел, операций и чтение результата.
    """

    delay_input: Tuple[str, str] = (By.CSS_SELECTOR, "#delay")
    num_submit: Tuple[str, str] = (By.XPATH, f"//span[text()='{"number"}']")
    action_submit: Tuple[str, str] = (By.XPATH, "//span[text() = '+']")
    result_submit: Tuple[str, str] = (By.XPATH, "//span[text() = '=']")
    result: Tuple[str, str] = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver: WebDriver, url: str) -> None:
        """Инициализирует Page Object калькулятора.

        :param driver: экземпляр WebDriver (например, webdriver.Chrome)
        :param url: адрес страницы калькулятора
        """
        self.driver: WebDriver = driver
        self.url: str = url
        self.wait: WebDriverWait = WebDriverWait(self.driver, 30)
        self.wait_60: WebDriverWait = WebDriverWait(self.driver, 60)

    @allure.step("Открываем страницу калькулятора")
    def open_pages(self) -> None:
        """Открывает страницу калькулятора в браузере."""
        self.driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

    @allure.step("Вводим задержку вычисления: {delay_seconds} сек.")
    def delay(self, delay_seconds: int) -> None:
        """Вводит задержку вычисления в поле #delay.

        :param delay_seconds: задержка в секундах
        """
        self.driver.find_element(
            *self.delay_input).clear()
        self.driver.find_element(
            *self.delay_input).send_keys()

    @allure.step("Нажимаем цифру: {number}")
    def num(self, number: str) -> None:
        """Нажимает кнопку с цифрой на калькуляторе.

        :param number: цифра в виде строки ("0"–"9")
        """
        self.num_submit = (
            By.XPATH, f"//span[text()='{number}']")
        self.driver.find_element(*self.num_submit).click()

    @allure.step("Нажимаем операцию сложения (+)")
    def action(self) -> None:
        """Нажимает кнопку операции «+»."""
        self.driver.find_element(
            *self.action_submit).click()

    @allure.step("Нажимаем кнопку «=»")
    def total(self) -> None:
        """Нажимает кнопку «=» (запуск вычисления)."""
        self.driver.find_element(
            *self.result_submit).click()

    @allure.step("Ожидаем появления результата: {text}")
    def end(self, text: str) -> bool:
        """Ожидает появления текста результата на экране калькулятора.

        :param text: ожидаемый текст результата
        :return: True, если текст появился в элементе экрана
        :rtype: bool
        """
        return self.wait_60.until(
            EC.text_to_be_present_in_element(self.result, text))