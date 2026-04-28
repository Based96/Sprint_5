from selenium.webdriver.support import expected_conditions as EC
from locators.locators import MainPageLocators, AuthModalLocators
from helpers.email_generator import generate_unique_email


class TestLogin:
    def test_successful_login(self, driver, wait):
        email = generate_unique_email()

        # Регистрация нового пользователя
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(AuthModalLocators.REGISTER_LINK)).click()

        wait.until(EC.visibility_of_element_located(AuthModalLocators.EMAIL_INPUT)).send_keys(email)
        driver.find_element(*AuthModalLocators.PASSWORD_INPUT).send_keys("Password123")
        driver.find_element(*AuthModalLocators.CONFIRM_PASSWORD_INPUT).send_keys("Password123")
        driver.find_element(*AuthModalLocators.CREATE_ACCOUNT_BUTTON).click()

        # Выход
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGOUT_BUTTON)).click()

        # Повторный вход
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(AuthModalLocators.EMAIL_INPUT)).send_keys(email)
        driver.find_element(*AuthModalLocators.PASSWORD_INPUT).send_keys("Password123")
        driver.find_element(*AuthModalLocators.LOGIN_BUTTON).click()

        # Проверка успешного входа
        logout_btn = wait.until(EC.visibility_of_element_located(MainPageLocators.LOGOUT_BUTTON))
        assert logout_btn.is_displayed()

        user_name = wait.until(EC.visibility_of_element_located(MainPageLocators.USER_NAME))
        assert "User" in user_name.text