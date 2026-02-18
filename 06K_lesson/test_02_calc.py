# test_02_calc.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def test_calculator(driver):
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
    wait = WebDriverWait(driver, 50)  # Увеличенное ожидание для 45 секунд

    # Вводим задержку
    delay_input = wait.until(EC.element_to_be_clickable((By.ID, "delay")))
    delay_input.clear()
    delay_input.send_keys("45")

    # Нажимаем кнопки калькулятора
    driver.find_element(By.XPATH, "//span[text()='7']").click()
    driver.find_element(By.XPATH, "//span[text()='+']").click()
    driver.find_element(By.XPATH, "//span[text()='8']").click()
    driver.find_element(By.XPATH, "//span[text()='=']").click()

    # Ожидаем результат через 45 секунд
    result = wait.until(EC.text_to_be_present_in_element((By.ID, "result"), "15"))
    assert driver.find_element(By.ID, "result").text == "15", "Результат должен быть 15"
