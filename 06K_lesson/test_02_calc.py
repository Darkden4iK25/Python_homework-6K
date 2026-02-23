# test_02_calc.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



@pytest.fixture
def driver():
    """Фикстура для инициализации драйвера Chrome."""
    driver = webdriver.Chrome()
    yield driver
    driver.quit()



def test_calculator(driver):
    """Тест проверки работы калькулятора с задержкой 45 с."""
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
    wait = WebDriverWait(driver, 50)  # Увеличенное ожидание для 45 секунд

    # Вводим задержку
    delay_input = wait.until(
        EC.element_to_be_clickable((By.ID, "delay"))
    )
    delay_input.clear()
    delay_input.send_keys("45")

    # Нажимаем кнопки калькулятора
    driver.find_element(By.XPATH, "//span[text()='7']").click()
    driver.find_element(By.XPATH, "//span[text()='+']").click()
    driver.find_element(By.XPATH, "//span[text()='8']").click()
    driver.find_element(By.XPATH, "//span[text()='=']").click()

    # Ожидаем результат через 45 секунд с использованием CSS-селектора
    wait.until(
        EC.text_to_be_present_in_element((By.CSS_SELECTOR, ".screen"), "15")
    )
    result = driver.find_element(By.CSS_SELECTOR, ".screen").text
    assert result == "15", f"Ожидалось 15, получено {result}"
