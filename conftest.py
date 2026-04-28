import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait


@pytest.fixture(scope='function')

def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.get("https://qa-desk.education-services.ru/")

    yield driver

    driver.quit()

@pytest.fixture(scope="function")
def wait(driver):
    return WebDriverWait(driver, 5)

@pytest.fixture
def existing_user():
    return {
        "email": "existing@test.com",
        "password": "ExistingPass123",
        "confirm_password": "ExistingPass123"
    }

@pytest.fixture
def invalid_email():
    return "invalid-email"

@pytest.fixture
def test_ad():
    return {
        "title": "Тестовое объявление",
        "description": "Описание товара",
        "price": "1500"
    }