import pytest
import allure
from urls import RECIPE_CREATE_URL
from data import recipe_data

@allure.suite('Проверки страницы создания рецепта')
class TestRecipeCreationPage:

    @allure.title('Переход на страницу создания рецепта по клику на кнопку "Создать рецепт" в хедере')
    def test_recipe_creation_button_leads_to_recipe_creation_page(self, recipe_creation_page, user_signin_fixture):

        recipe_creation_page.click_on_create_recipe_button_header()
        is_on_recipe_creation_page = recipe_creation_page.check_on_recipe_creation_page()
        assert is_on_recipe_creation_page

    
    @allure.title('Создание рецепта')
    def test_recipe_creation(self, recipe_creation_page, user_signin_fixture):

        recipe_creation_page.go_to_url(RECIPE_CREATE_URL)  
        # ввод названия рецепта    
        recipe_creation_page.fill_name_input(recipe_data['recipe_name'])
        # добавление первого ингредиента
        recipe_creation_page.fill_ingredients_input(recipe_data['ingredient_1'])
        recipe_creation_page.click_on_ingredient_1()
        recipe_creation_page.fill_amount_input(recipe_data['amount_1'])
        recipe_creation_page.click_on_add_ingredient_button()
        # добавление второго ингредиента
        recipe_creation_page.fill_ingredients_input(recipe_data['ingredient_2'])
        recipe_creation_page.click_on_ingredient_2()
        recipe_creation_page.fill_amount_input(recipe_data['amount_2'])
        recipe_creation_page.click_on_add_ingredient_button()
        # добавление третьего ингредиента
        recipe_creation_page.fill_ingredients_input(recipe_data['ingredient_3'])
        recipe_creation_page.click_on_ingredient_3()
        recipe_creation_page.fill_amount_input(recipe_data['amount_3'])
        recipe_creation_page.click_on_add_ingredient_button()
        # ввод времени приготовления
        recipe_creation_page.fill_cooking_time_input(recipe_data['cooking_time'])
        # ввод описания рецепта
        recipe_creation_page.fill_recipe_description_input(recipe_data['recipe_description'])
        # загрузка фото
        recipe_creation_page.upload_photo()
        # клик на кнопку "Создать рецепт"
        recipe_creation_page.click_on_create_recipe_button()
        recipe_card_is_present = recipe_creation_page.check_created_recipe_card()
        recipe_name_is_displayed = recipe_creation_page.check_created_recipe_name()
        assert recipe_card_is_present
        assert recipe_name_is_displayed