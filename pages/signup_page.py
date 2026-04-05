from pages.base_page import BasePage
import allure
from locators.signup_page_locators import SignupPageLocators
from locators.header_locators import HeaderLocators
from locators.signin_page_locators import SigninPageLocators

class SignupPage(BasePage):

    @allure.step('Клик на кнопку Создать аккаунт (в хедере)')
    def click_on_signup_button_header(self):
        self.click_on_element(HeaderLocators.CREATE_ACC_BUTTON)

    @allure.step('Поиск заголовка Регистрация')
    def check_is_on_signup_page(self):
        return self.find_element_with_wait(SignupPageLocators.REGISTRATION)   

    @allure.step('Заполнение поля Имя') 
    def fill_name_input(self, name):
        self.add_text_to_input(SignupPageLocators.NAME, name)

    @allure.step('Заполнение поля Фамилия')  
    def fill_last_name_input(self, last_name):
        self.add_text_to_input(SignupPageLocators.LAST_NAME, last_name) 

    @allure.step('Заполнение поля Имя пользователя')
    def fill_username_input(self, username):
        self.add_text_to_input(SignupPageLocators.USERNAME, username)

    @allure.step('Заполнение поля Адрес электронной почты')
    def fill_email_input(self, email):
        self.add_text_to_input(SignupPageLocators.EMAIL, email)

    @allure.step('Заполнение поля Пароль')
    def fill_password_input(self, password):
        self.add_text_to_input(SignupPageLocators.PASSWORD, password)

    @allure.step('Клик на кнопку Создать аккаунт')
    def click_on_signup_button(self):
        self.click_on_element(SignupPageLocators.CREATE_ACC_BUTTON)

    @allure.step('Поиск элемента Войти на сайт - для проверки перехода на страницу авторизации')
    def check_is_on_signin_page(self):
        return self.find_element_with_wait(SigninPageLocators.LOGIN_HEADER)
        
    @allure.step('Проверка отображения элементов формы авторизации')    
    def check_signin_form(self):
        email_input = self.find_element_with_wait(SigninPageLocators.EMAIL_INPUT)
        password_input = self.find_element_with_wait(SigninPageLocators.PASSWORD_INPUT)
        return email_input, password_input
        

