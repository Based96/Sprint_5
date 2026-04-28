from selenium.webdriver.support import expected_conditions as EC
from locators.locators import MainPageLocators, AuthModalLocators
from helpers.email_generator import generate_unique_email


class TestRegistration:
    def test_successful_registration(self, driver, wait):
        email = generate_unique_email()

        # Открываем форму регистрации
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(AuthModalLocators.REGISTER_LINK)).click()

        # Заполняем форму
        wait.until(EC.visibility_of_element_located(AuthModalLocators.EMAIL_INPUT)).send_keys(email)
        driver.find_element(*AuthModalLocators.PASSWORD_INPUT).send_keys("Password123")
        driver.find_element(*AuthModalLocators.CONFIRM_PASSWORD_INPUT).send_keys("Password123")
        driver.find_element(*AuthModalLocators.CREATE_ACCOUNT_BUTTON).click()

        # Проверяем, что появилась кнопка "Выйти" (признак успешной авторизации)
        logout_btn = wait.until(EC.visibility_of_element_located(MainPageLocators.LOGOUT_BUTTON))
        assert logout_btn.is_displayed()

        # Проверяем, что появилось имя пользователя "User."
        user_name = wait.until(EC.visibility_of_element_located(MainPageLocators.USER_NAME))
        assert "User" in user_name.text

    def test_registration_with_invalid_email(self, driver, wait, invalid_email):
        # Открываем форму регистрации
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(AuthModalLocators.REGISTER_LINK)).click()

        # Вводим невалидный email и отправляем
        wait.until(EC.visibility_of_element_located(AuthModalLocators.EMAIL_INPUT)).send_keys(invalid_email)
        driver.find_element(*AuthModalLocators.CREATE_ACCOUNT_BUTTON).click()

        # Проверяем появление ошибок
        email_error = wait.until(EC.visibility_of_element_located(AuthModalLocators.EMAIL_FIELD_ERROR))
        assert email_error.is_displayed()

        password_error = wait.until(EC.visibility_of_element_located(AuthModalLocators.PASSWORD_FIELD_ERROR))
        assert password_error.is_displayed()

        confirm_error = wait.until(EC.visibility_of_element_located(AuthModalLocators.CONFIRM_PASSWORD_FIELD_ERROR))
        assert confirm_error.is_displayed()

        error_message = wait.until(EC.visibility_of_element_located(AuthModalLocators.EMAIL_ERROR_MESSAGE))
        assert "Ошибка" in error_message.text

    def test_registration_existing_user(self, driver, wait, existing_user):
        # Открываем форму регистрации
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(AuthModalLocators.REGISTER_LINK)).click()

        # Заполняем форму данными существующего пользователя
        wait.until(EC.visibility_of_element_located(AuthModalLocators.EMAIL_INPUT)).send_keys(existing_user["email"])
        driver.find_element(*AuthModalLocators.PASSWORD_INPUT).send_keys(existing_user["password"])
        driver.find_element(*AuthModalLocators.CONFIRM_PASSWORD_INPUT).send_keys(existing_user["confirm_password"])
        driver.find_element(*AuthModalLocators.CREATE_ACCOUNT_BUTTON).click()

        # Проверяем появление ошибок
        email_error = wait.until(EC.visibility_of_element_located(AuthModalLocators.EMAIL_FIELD_ERROR))
        assert email_error.is_displayed()

        password_error = wait.until(EC.visibility_of_element_located(AuthModalLocators.PASSWORD_FIELD_ERROR))
        assert password_error.is_displayed()

        confirm_error = wait.until(EC.visibility_of_element_located(AuthModalLocators.CONFIRM_PASSWORD_FIELD_ERROR))
        assert confirm_error.is_displayed()

        error_message = wait.until(EC.visibility_of_element_located(AuthModalLocators.EMAIL_ERROR_MESSAGE))
        assert "Ошибка" in error_message.text