from selenium.webdriver.support import expected_conditions as EC
from locators.locators import MainPageLocators, AuthModalLocators
from helpers.email_generator import generate_unique_email


class TestLogout:
    def test_successful_logout(self, driver, wait):
        email = generate_unique_email()

        # Регистрация
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(AuthModalLocators.REGISTER_LINK)).click()

        wait.until(EC.visibility_of_element_located(AuthModalLocators.EMAIL_INPUT)).send_keys(email)
        driver.find_element(*AuthModalLocators.PASSWORD_INPUT).send_keys("Password123")
        driver.find_element(*AuthModalLocators.CONFIRM_PASSWORD_INPUT).send_keys("Password123")
        driver.find_element(*AuthModalLocators.CREATE_ACCOUNT_BUTTON).click()

        # Проверка, что мы авторизованы
        logout_btn = wait.until(EC.visibility_of_element_located(MainPageLocators.LOGOUT_BUTTON))
        assert logout_btn.is_displayed()

        # Выход
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGOUT_BUTTON)).click()

        # Проверка, что кнопка "Выйти" исчезла
        logout_invisible = EC.invisibility_of_element_located(MainPageLocators.LOGOUT_BUTTON)
        assert wait.until(logout_invisible)

        # Проверка, что кнопка "Вход и регистрация" появилась
        login_btn = wait.until(EC.visibility_of_element_located(MainPageLocators.LOGIN_BUTTON))
        assert login_btn.is_displayed()