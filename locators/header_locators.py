from selenium.webdriver.common.by import By

class HeaderLocators:

    CREATE_ACC_BUTTON = (By.XPATH, "//a[text()='Создать аккаунт']") # Кнопка "Создать аккаунт" в хедере
    LOGIN_BUTTON = (By.XPATH, "//a[text()='Войти']") # Кнопка "Войти" в хедере
    RECIPES_BUTTON = (By.XPATH, "//a[text()='Рецепты']") # Кнопка "Рецепты" в хедере
    SIGNOUT_BUTTON = (By.XPATH, "//a[text()='Выход']") # Кнопка "Выход"
    CREATE_RECIPE_BUTTON = (By.XPATH, "//a[text()='Создать рецепт']") # Кнопка "Создать рецепт"