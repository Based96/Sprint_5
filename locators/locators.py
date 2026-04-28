from selenium.webdriver.common.by import By

class MainPageLocators:
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Вход и регистрация')]")
    CREATE_AD_BUTTON = (By.XPATH, "//button[contains(text(), 'Разместить объявление')]")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выйти')]")
    USER_NAME = (By.XPATH, "//h3[contains(text(), 'User.')]")

class AuthModalLocators:
    REGISTER_LINK = (By.XPATH, "//button[contains(text(), 'Нет аккаунта')]")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Создать аккаунт')]")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")
    EMAIL_INPUT = (By.XPATH, "//input[@name='email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='password']")
    CONFIRM_PASSWORD_INPUT = (By.XPATH, "//input[@name='submitPassword']")
    EMAIL_ERROR_MESSAGE = (By.XPATH, "//*[contains(text(), 'Ошибка')]")
    EMAIL_FIELD_ERROR = (By.XPATH, "//input[@name='email']/parent::div[contains(@class, 'input_inputError__fLUP9')]")
    PASSWORD_FIELD_ERROR = (By.XPATH, "//input[@name='password']/parent::div[contains(@class, 'input_inputError__fLUP9')]")
    CONFIRM_PASSWORD_FIELD_ERROR = (By.XPATH, "//input[@name='submitPassword']/parent::div[contains(@class, 'input_inputError__fLUP9')]")

class CreateAdPageLocators:
    AUTH_REQUIRED_MODAL = (By.XPATH, "//h1[contains(text(), 'Чтобы разместить объявление, авторизуйтесь')]")
    PAGE_TITLE = (By.XPATH, "//h1[contains(text(), 'Новое объявление')]")
    TITLE_INPUT = (By.XPATH, "//input[@name='name']")
    DESCRIPTION_INPUT = (By.XPATH, "//textarea[@name='description']")
    PRICE_INPUT = (By.XPATH, "//input[@name='price']")
    PUBLISH_BUTTON = (By.XPATH, "//button[contains(text(), 'Опубликовать')]")