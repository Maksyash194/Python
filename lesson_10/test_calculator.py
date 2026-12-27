import allure
import pytest
from calculator_page import PagesCalculator
from selenium import webdriver


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.epic("Веб-приложения")
@allure.feature("Калькулятор")
@allure.story("Проверка сложения с задержкой")
@allure.title("Операция в калькуляторе 7 + 8 = 15")
@allure.description(
    "Пользователь задаёт задержку, вводит числа и операцию, "
    "ожидает корректный результат с учётом медленного вычисления."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_calculator(driver: webdriver.Chrome) -> None:
    page = PagesCalculator(
        driver,
        url="https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

    with allure.step("Открываем страницу калькулятора"):
        page.open_pages()

    with allure.step("Задаём задержку 45 секунд"):
        page.delay(45)

    with allure.step("Вводим первое число 7"):
        page.num("7")

    with allure.step("Нажимаем плюс"):
        page.action()

    with allure.step("Вводим второе число 8"):
        page.num("8")

    with allure.step("Нажимаем равно"):
        page.total()

    with allure.step("Проверяем, что на экране появилось 15"):
        assert page.end("15")
    