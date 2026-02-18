# test_01_form.py
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    driver = webdriver.Edge()  # или Safari()
    yield driver
    driver.quit()

def test_form_validation(driver):
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/data-types.html")
    wait = WebDriverWait(driver, 10)

    # Заполняем форму
    first_name = wait.until(EC.element_to_be_clickable((By.NAME, "first-name")))
    first_name.send_keys("Иван")

    last_name = driver.find_element(By.NAME, "last-name")
    last_name.send_keys("Петров")

    address = driver.find_element(By.NAME, "address")
    address.send_keys("Ленина, 55-3")

    email = driver.find_element(By.NAME, "e-mail")
    email.send_keys("test@skypro.com")

    phone = driver.find_element(By.NAME, "phone")
    phone.send_keys("+7985899998787")

    zip_code = driver.find_element(By.NAME, "zip-code")
    zip_code.clear()  # оставляем пустым

    city = driver.find_element(By.NAME, "city")
    city.send_keys("Москва")

    country = driver.find_element(By.NAME, "country")
    country.send_keys("Россия")

    # Ищем элемент по ID, если name="job" не существует
    try:
        job = wait.until(EC.element_to_be_clickable((By.ID, "job")))
    except:
        # Если ID тоже не найден, попробуйте другой локатор
        job = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[placeholder='Job position']")))
    job.send_keys("QA")

    company = driver.find_element(By.NAME, "company")
    company.send_keys("SkyPro")

    # Нажимаем Submit
    submit_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    submit_button.click()

    # Проверяем валидацию полей
    zip_code_field = wait.until(EC.presence_of_element_located((By.ID, "zip-code")))
    assert "border-color: rgb(220, 53, 69)" in zip_code_field.get_attribute("style"), "Zip code должен быть подсвечен красным"

    # Остальные поля должны быть подсвечены зелёным
    green_fields = [
        driver.find_element(By.ID, "first-name"),
        driver.find_element(By.ID, "last-name"),
        driver.find_element(By.ID, "address"),
        driver.find_element(By.ID, "e-mail"),
        driver.find_element(By.ID, "phone"),
        driver.find_element(By.ID, "city"),
        driver.find_element(By.ID, "country"),
        driver.find_element(By.ID, "job"),
        driver.find_element(By.ID, "company")
    ]

    for field in green_fields:
        assert "border-color: rgb(40, 167, 69)" in field.get_attribute("style"), f"Поле {field.get_attribute('id')} должно быть подсвечено зелёным"
