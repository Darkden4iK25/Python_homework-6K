# test_03_shop.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()

def test_shop_purchase(driver):
    driver.get("https://www.saucedemo.com/")
    wait = WebDriverWait(driver, 10)

    # Авторизация
    username = wait.until(EC.element_to_be_clickable((By.ID, "user-name")))
    username.send_keys("standard_user")
    password = driver.find_element(By.ID, "password")
    password.send_keys("secret_sauce")
    login_button = driver.find_element(By.ID, "login-button")
    login_button.click()

    # Добавляем товары в корзину
    backpack = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[text()='Sauce Labs Backpack']/ancestor::div[@class='inventory_item']//button")))
    backpack.click()

    tshirt = driver.find_element(By.XPATH, "//div[text()='Sauce Labs Bolt T-Shirt']/ancestor::div[@class='inventory_item']//button")
    tshirt.click()

    onesie = driver.find_element(By.XPATH, "//div[text()='Sauce Labs Onesie']/ancestor::div[@class='inventory_item']//button")
    onesie.click()

    # Переходим в корзину
    cart_badge = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link")))
    cart_badge.click()

    # Checkout
    checkout_button = wait.until(EC.element_to_be_clickable((By.ID, "checkout")))
    checkout_button.click()

    # Заполняем форму
    first_name = wait.until(EC.element_to_be_clickable((By.ID, "first-name")))
    first_name.send_keys("Test")
    last_name = driver.find_element(By.ID, "last-name")
    last_name.send_keys("User")
    postal_code = driver.find_element(By.ID, "postal-code")
    postal_code.send_keys("12345")
    continue_button = driver.find_element(By.ID, "continue")