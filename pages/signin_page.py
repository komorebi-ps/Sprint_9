from pages.base_page import BasePage
import allure
from locators.main_page_locators import MainPageLocators
from locators.header_locators import HeaderLocators
from locators.signin_page_locators import SigninPageLocators
from urls import SIGNIN_URL

class SigninPage(BasePage):

    @allure.step('Клик на кнопку "Войти" (в хедере)')
    def click_on_signin_button_header(self):
        self.click_on_element(HeaderLocators.LOGIN_BUTTON)

    @allure.step('Поиск заголовка "Войти на сайт"')
    def check_is_on_signin_page(self):
        return self.find_element_with_wait(SigninPageLocators.LOGIN_HEADER)
    
    @allure.step('Заполнение поля "Электронная почта"')
    def fill_email_input(self, email):
        self.add_text_to_input(SigninPageLocators.EMAIL_INPUT, email)

    @allure.step('Заполнение поля "Пароль"')    
    def fill_password_input(self, password):
        self.add_text_to_input(SigninPageLocators.PASSWORD_INPUT, password)

    @allure.step('Клик на кнопку "Войти"')
    def click_on_signin_button(self):
        self.click_on_element(SigninPageLocators.LOGIN_BUTTON)

    @allure.step('Проверка наличия кнопки "Выход"')
    def check_signout_button(self):
        return self.find_element_with_wait(HeaderLocators.SIGNOUT_BUTTON)
    
    @allure.step('Проверка нахождения на главной странице')
    def check_is_on_main_page(self):
        return self.find_element_with_wait(MainPageLocators.RECIPES_HEADER)
    
    @allure.step('Выход и проверка появления кнопки "Создать аккаунт"')
    def sign_out(self):
        self.click_on_element(HeaderLocators.SIGNOUT_BUTTON)
        return self.find_element_with_wait(HeaderLocators.CREATE_ACC_BUTTON)


    # метод авторизации для фикстуры
    @allure.step('Авторизация')
    def sign_in(self, email, password):
        self.go_to_url(SIGNIN_URL)
        self.fill_email_input(email)
        self.fill_password_input(password)
        self.click_on_signin_button()
        self.check_signout_button()