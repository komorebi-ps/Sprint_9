import pytest
import allure
from urls import SIGNIN_URL, SIGNUP_URL
from data import existing_user_data

@allure.suite('Проверки страницы авторизации')
class TestSigninPage:

    @allure.title('Переход на страницу авторизации по клику на кнопку "Войти" в хедере')
    def test_signin_button_leads_to_signin_page(self, signin_page):

        signin_page.go_to_url(SIGNUP_URL)
        signin_page.click_on_signin_button_header()
        is_on_signin_page = signin_page.check_is_on_signin_page()
        assert is_on_signin_page # Проверяем, что произошел переход на страницу авторизации

    
    @allure.title('Авторизация')
    def test_autorization(self, signin_page):

        signin_page.go_to_url(SIGNIN_URL)
        signin_page.fill_email_input(existing_user_data['username'])
        signin_page.fill_password_input(existing_user_data['password'])
        signin_page.click_on_signin_button()
        signout_button_is_present = signin_page.check_signout_button()
        is_on_main_page = signin_page.check_is_on_main_page()
        assert signout_button_is_present # Проверяем, что появилась кнопка "Выход"
        assert is_on_main_page # Проверяем, что произошел переход на главную страницу

    





