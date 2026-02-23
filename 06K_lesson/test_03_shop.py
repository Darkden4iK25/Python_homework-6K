# test_03_shop.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



@pytest.fixture
def driver():
    """Фикстура для инициализации драйвера Firefox."""
    driver = webdriver.Firefox()
    yield driver
    driver.quit()



def test_shop_purchase(driver):
    """Тест покупки товаров в интернет‑магазине saucedemo.com."""
    driver.get("https://www.saucedemo.com/")
    wait = WebDriverWait(driver, 10)

    # Авторизация
    username = wait.until(EC.element_to_be_clickable((By.ID, "user-name")))
    username.send_keys("standard_user")

    password = driver.find_element(By.ID, "password")
    password.send_keys("secret_sauce")

    login_button = driver.find_element(By.ID, "login-button")
    login_button.click()

    # Добавляем товары в корзину — упрощённые локаторы через data-test атрибуты
    backpack = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']"))
    )
    backpack.click()

    tshirt = driver.find_element(
        By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-bolt-t-shirt']"
    )
    tshirt.click()

    onesie = driver.find_element(
        By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-onesie']"
    )
    onesie.click()

    # Проверяем количество товаров в корзине
    cart_badge = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
    )
    assert cart_badge.text == "3", f"Ожидалось 3 товара в корзине, получено {cart_badge.text}"

    # Переходим в корзину
    cart_link = driver.find_element(By.CLASS_NAME, "shopping_cart_link")
    cart_link.click()

    # Checkout
    checkout_button = wait.until(
        EC.element_to_be_clickable((By.ID, "checkout"))
    )
    checkout_button.click()

    # Заполняем форму
    first_name = wait.until(EC.element_to_be_clickable((By.ID, "first-name")))
    first_name.send_keys("Test")

    last_name = driver.find_element(By.ID, "last-name")
    last_name.send_keys("User")

    postal_code = driver.find_element(By.ID, "postal-code")
    postal_code.send_keys("12345")

    continue_button = driver.find_element(By.ID, "continue")
    continue_button.click()

    # Проверки после заполнения формы
    wait.until(EC.url_contains("checkout-step-two"))

    # Проверяем, что перешли на страницу подтверждения заказа
    confirmation_header = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".title"))
    )
    assert "checkout: overview" in confirmation_header.text.lower(), \
        "Не удалось перейти на страницу подтверждения заказа"

    # Проверяем итоговую сумму (опциональная проверка — если нужно)
    total_label = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".summary_total_label"))
    )
    # В реальном тесте можно добавить проверку конкретной суммы, здесь просто убеждаемся, что элемент есть
    assert total_label.is_displayed(), "Элемент с итоговой суммой не отображается"
