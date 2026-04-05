import pytest
import allure
from urls import SIGNIN_URL, SIGNUP_URL
from helpers import generate_user_data

@allure.suite('Проверки страницы регистрации')
class TestSignUp:
    
    @allure.title('Переход на страницу регистрации по клику на "Создать аккаунт"')
    def test_signup_button_leads_to_signup_page(self, signup_page):
        signup_page.go_to_url(SIGNIN_URL)
        signup_page.click_on_signup_button_header()
        is_on_signup_page = signup_page.check_is_on_signup_page()
        assert is_on_signup_page # Проверяем, что произошел переход на страницу регистрации

    @allure.title('Создание аккаунта')
    def test_create_account(self, signup_page):
        user_data = generate_user_data()
        signup_page.go_to_url(SIGNUP_URL)
        signup_page.fill_name_input(user_data['name'])
        signup_page.fill_last_name_input(user_data['last_name'])
        signup_page.fill_username_input(user_data['username'])
        signup_page.fill_email_input(user_data['email'])
        signup_page.fill_password_input(user_data['password'])
        signup_page.click_on_signup_button()
        is_on_signin_page = signup_page.check_is_on_signin_page()
        signin_inputs_are_present = signup_page.check_signin_form()
        assert is_on_signin_page # Проверяем, что произошел переход на страницу авторизации
        assert signin_inputs_are_present # Проверяем, что поля формы авторизации отображаются

