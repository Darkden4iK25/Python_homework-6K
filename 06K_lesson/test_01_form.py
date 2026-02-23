from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



def test_form_submission():
    """Тест проверки валидации формы на странице data-types.html."""
    driver = webdriver.Edge()

    try:
        driver.get("https://bonigarcia.dev/selenium-webdriver-java/data-types.html")

        # Данные для заполнения формы — структурируем в словарь для удобства
        form_data = {
            "first-name": "Иван",
            "last-name": "Петров",
            "address": "Ленина, 55-3",
            "e-mail": "test@skypro.com",
            "phone": "+7985899998787",
            "city": "Москва",
            "country": "Россия",
            "job-position": "QA",
            "company": "SkyPro",
        }

        # Заполняем все поля из словаря
        for field_name, value in form_data.items():
            field = driver.find_element(By.NAME, field_name)
            field.send_keys(value)

        # Оставляем ZIP-код пустым
        zip_code_field = driver.find_element(By.NAME, "zip-code")
        zip_code_field.clear()

        # Находим и кликаем кнопку отправки
        submit_button = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-outline-primary"))
        )
        submit_button.click()

        # Ждём обработки валидации
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.ID, "zip-code"))
        )

        # Проверяем, что ZIP-код подсвечен красным
        zip_code_class = zip_code_field.get_attribute("class")
        assert "alert-danger" in zip_code_class, "Zip code не подсвечен красным"

        # Цикл для проверки зелёных полей — используем ID из ключей словаря
        green_field_ids = [
            "first-name",
            "last-name",
            "address",
            "e-mail",
            "phone",
            "city",
            "country",
            "job-position",
            "company",
        ]

        for field_id in green_field_ids:
            field = driver.find_element(By.ID, field_id)
            field_class = field.get_attribute("class")
            assert "alert-success" in field_class, f"Поле {field_id} не подсвечено зелёным"

    finally:
        driver.quit()
