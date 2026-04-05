from selenium.webdriver.common.by import By

class SignupPageLocators:

    REGISTRATION = (By.XPATH, '//h1[text()="Регистрация"]') # Заголовок "Регистрация"
    NAME = (By.NAME, 'first_name') # Поле ввода имени
    LAST_NAME = (By.NAME, 'last_name') # Поле ввода фамилии
    USERNAME = (By.NAME, 'username') # Поле ввода имени пользователя
    EMAIL = (By.NAME, 'email') # Поле ввода почтового адреса
    PASSWORD = (By.NAME, 'password') # Поле ввода пароля
    CREATE_ACC_BUTTON = (By.XPATH, '//button[text()="Создать аккаунт"]') # Кнопка "Создать аккаунт"

