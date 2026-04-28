from selenium.webdriver.support import expected_conditions as EC
from locators.locators import MainPageLocators, AuthModalLocators, CreateAdPageLocators
from helpers.email_generator import generate_unique_email
from selenium.webdriver.common.by import By


class TestCreateAd:
    def test_create_ad_unauthorized(self, driver, wait):

        # Нажимаем на кнопку "Разместить объявление" на главной странице
        wait.until(EC.element_to_be_clickable(MainPageLocators.CREATE_AD_BUTTON)).click()
        # Проверяем, что появилось модальное окно
        auth_modal = wait.until(EC.visibility_of_element_located(CreateAdPageLocators.AUTH_REQUIRED_MODAL))
        assert auth_modal.is_displayed()
        # Закрыть модальное окно
        close_btn = driver.find_element(By.XPATH, "//button[contains(@class, 'popUp_XBtn__uEWoB')]")
        close_btn.click()

    # Создание объявления авторизованным пользователем
    def test_create_ad_authorized(self, driver, wait, test_ad):
        """Тест: создание объявления авторизованным пользователем"""
        email = generate_unique_email()

        # Регистрация
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(AuthModalLocators.REGISTER_LINK)).click()

        wait.until(EC.visibility_of_element_located(AuthModalLocators.EMAIL_INPUT)).send_keys(email)
        driver.find_element(*AuthModalLocators.PASSWORD_INPUT).send_keys("Password123")
        driver.find_element(*AuthModalLocators.CONFIRM_PASSWORD_INPUT).send_keys("Password123")
        driver.find_element(*AuthModalLocators.CREATE_ACCOUNT_BUTTON).click()

        wait.until(EC.visibility_of_element_located(MainPageLocators.LOGOUT_BUTTON))

        # Переход на страницу создания объявления
        create_btn = wait.until(EC.element_to_be_clickable(MainPageLocators.CREATE_AD_BUTTON))
        create_btn.click()

        # Заполнение формы
        wait.until(EC.visibility_of_element_located(CreateAdPageLocators.PAGE_TITLE))
        wait.until(EC.visibility_of_element_located(CreateAdPageLocators.TITLE_INPUT)).send_keys(test_ad["title"])
        driver.find_element(*CreateAdPageLocators.DESCRIPTION_INPUT).send_keys(test_ad["description"])
        driver.find_element(*CreateAdPageLocators.PRICE_INPUT).send_keys(test_ad["price"])

        # Публикация
        driver.find_element(*CreateAdPageLocators.PUBLISH_BUTTON).click()

        # После публикации редирект на главную страницу, проверяем наличие объявления в ленте
        page_source = driver.page_source
        assert test_ad["title"] in page_source