from pages.base_page import BasePage
import allure
from locators.recipe_creation_page_locators import RecipeCreationPageLocators
from locators.header_locators import HeaderLocators



class RecipeCreationPage(BasePage):

    @allure.step('Клик на "Создать рецепт"')    
    def click_on_create_recipe_button_header(self):
        self.click_on_element(HeaderLocators.CREATE_RECIPE_BUTTON)

    @allure.step('Проверка нахождения на странице создания рецепта')
    def check_on_recipe_creation_page(self):
        return self.find_element_with_wait(RecipeCreationPageLocators.RECIPE_CREATION_HEADER)
    
    @allure.step('Заполнение поля ввода "Название"')
    def fill_name_input(self, recipe_name):
        self.add_text_to_input(RecipeCreationPageLocators.RECIPE_NAME_INPUT, recipe_name)

    @allure.step('Клик на тег "Обед"')
    def click_on_tag_lunch(self):
        self.click_on_element(RecipeCreationPageLocators.TAG_LUNCH)

    @allure.step('Клик на тег "Ужин"')
    def click_on_tag_dinner(self):
        self.click_on_element(RecipeCreationPageLocators.TAG_DINNER)

    @allure.step('Заполнение поля "Ингредиенты"')
    def fill_ingredients_input(self, ingredient):
        self.add_text_to_input(RecipeCreationPageLocators.INGREDIENTS_INPUT, ingredient)

    @allure.step('Клик на ингредиент 1')
    def click_on_ingredient_1(self):
        self.click_on_element(RecipeCreationPageLocators.INGREDIENT_1)

    @allure.step('Клик на ингредиент 2')
    def click_on_ingredient_2(self):
        self.click_on_element(RecipeCreationPageLocators.INGREDIENT_2)     

    @allure.step('Клик на ингредиент 3')
    def click_on_ingredient_3(self):
        self.click_on_element(RecipeCreationPageLocators.INGREDIENT_3)      

    @allure.step('Заполнение поля количества ингредиента')
    def fill_amount_input(self, amount):
        self.add_text_to_input(RecipeCreationPageLocators.AMOUNT_INPUT, amount)

    @allure.step('Клик на кнопку "Добавить ингредиент"')
    def click_on_add_ingredient_button(self):
        self.click_on_element(RecipeCreationPageLocators.ADD_INGREDIENT_BUTTON)

    @allure.step('Заполнение поля "Время приготовления"')
    def fill_cooking_time_input(self, cooking_time):
        self.add_text_to_input(RecipeCreationPageLocators.COOKING_TIME_INPUT, cooking_time)

    @allure.step('Заполнение поля "Описание рецепта"')
    def fill_recipe_description_input(self, recipe_description):
        self.add_text_to_input(RecipeCreationPageLocators.RECIPE_DESCRIPTION_INPUT, recipe_description)

    @allure.step('Загрузка фото')
    def upload_photo(self):
        image_path = 'assets/temp_JKGbSLV.jpeg'
        self.send_file(RecipeCreationPageLocators.FILE_INPUT, image_path)

    @allure.step('Клик на кнопку "Создать рецепт"')
    def click_on_create_recipe_button(self):
        self.click_on_element(RecipeCreationPageLocators.CREATE_RECIPE_BUTTON)

    @allure.step('Поиск карточки созданного рецепта')
    def check_created_recipe_card(self):
        return self.find_element_with_wait(RecipeCreationPageLocators.CREATED_RECIPE_CARD)

    @allure.step('Поиск имени созданного рецепта')
    def check_created_recipe_name(self):
        return self.find_element_with_wait(RecipeCreationPageLocators.CREATED_RECIPE_NAME)

