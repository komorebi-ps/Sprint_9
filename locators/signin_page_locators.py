from selenium.webdriver.common.by import By

class SigninPageLocators:

    CREATE_ACC_BUTTON = (By.XPATH, "//a[text()='Создать аккаунт']") # Кнопка "Создать аккаунт"
    EMAIL_INPUT = (By.XPATH, '//input[@name="email"]') # Поле ввода почтового адреса
    PASSWORD_INPUT = (By.XPATH, '//input[@name="password"]') # Поле ввода пароля
    LOGIN_BUTTON = (By.XPATH, '//button[text()="Войти"]') # Кнопка "Войти"
    LOGIN_HEADER = (By.XPATH, "//h1[text()='Войти на сайт']") # Заголовок "Войти на сайт"
