from selenium.webdriver.common.by import By
from data import recipe_data

class RecipeCreationPageLocators:

    RECIPE_CREATION_HEADER = (By.XPATH, "//h1[text()='Создание рецепта']") # Заголовок "Создание рецепта"
    RECIPE_NAME_INPUT = (By.XPATH, "//div[text()='Название рецепта']/following-sibling::input") # Поле ввода названия ингредиента
    TAG_BREAKFAST = (By.XPATH, "//span[text()='Завтрак']/../button") # Тег "Завтрак"
    TAG_LUNCH = (By.XPATH, "//span[text()='Обед']/../button") # Тег "Обед"
    TAG_DINNER = (By.XPATH, "//span[text()='Ужин']/../button") # Тег "Ужин"
    INGREDIENTS_INPUT = (By.XPATH, "//div[text()='Ингредиенты']/following-sibling::input") # Поле ввода ингредиента
    ADD_INGREDIENT_BUTTON = (By.XPATH, "//div[text()='Добавить ингредиент']") # Кнопка "Добавить ингредиент"
    AMOUNT_INPUT = (By.XPATH, "//input[contains(@class, 'styles_ingredientsAmountValue')]") # Поле ввода колтчества ингредиента
    INGREDIENT_1 = (By.XPATH, f"//div[contains(@class, 'styles_container')]/div[text()='{recipe_data['ingredient_1']}']") # Ингредиент 1 в выпадающем списке
    INGREDIENT_2 = (By.XPATH, f"//div[contains(@class, 'styles_container')]/div[text()='{recipe_data['ingredient_2']}']") # Ингредиент 2 в выпадающем списке
    INGREDIENT_3 = (By.XPATH, f"//div[contains(@class, 'styles_container')]/div[text()='{recipe_data['ingredient_3']}']") # Ингредиент 3 в выпадающем списке
    COOKING_TIME_INPUT = (By.XPATH, "//div[text()='Время приготовления']/following-sibling::input") # Поле ввода времени приготовления
    RECIPE_DESCRIPTION_INPUT = (By.XPATH, "//div[text()='Описание рецепта']/following-sibling::textarea") # Поле ввода описания рецепта
    FILE_INPUT = (By.XPATH, "//*[@type='file']") # Локатор для загрузки фото
    CREATE_RECIPE_BUTTON = (By.XPATH, "//button[text()='Создать рецепт']") # Кнопка "Создать рецепт"
    CREATED_RECIPE_NAME = (By.XPATH, "//h1[contains(@class, 'styles_single-card__title')]") # Имя созданного рецепта в карточке
    CREATED_RECIPE_CARD = (By.XPATH, f"//div[contains(@class, 'styles_single-card')]/img[@alt='{recipe_data['recipe_name']}']") # Карточка рецепта