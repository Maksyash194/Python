import allure
import pytest
from shop_page import ShopPage
from selenium import webdriver


@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.epic("Веб-приложения")
@allure.feature("Магазин")
@allure.story("Оформление заказа с несколькими товарами")
@allure.title("Магазин: итоговая сумма корзины равна $58.29")
@allure.description(
    "Пользователь авторизуется, добавляет товары в корзину, "
    "оформляет заказ и проверяет корректность итоговой суммы."
)
@allure.severity(allure.severity_level.BLOCKER)
def test_shop_total(driver: webdriver.Firefox) -> None:
    page = ShopPage(
        driver,
        url="https://www.saucedemo.com/")

    with allure.step("Открываем страницу магазина"):
        page.open()

    with allure.step("Авторизуемся пользователем standard_user"):
        page.login()

    with allure.step("Добавляем товары в корзину"):
        page.add_to_cart("sauce-labs-backpack")
        page.add_to_cart("sauce-labs-bolt-t-shirt")
        page.add_to_cart("sauce-labs-onesie")

    with allure.step("Открываем корзину и переходим к оформлению"):
        page.open_cart()

    with allure.step("Заполняем форму данных получателя"):
        page.form("Максим", "Малинин", "454079")

    with allure.step("Подтверждаем данные"):
        page.Continue()

    with allure.step("Сверяем итоговую сумму"):
        total = page.get_total_price()
        assert total == "Total: $58.29", \
            f"Ожидали $58.29, получено '{total}'"
