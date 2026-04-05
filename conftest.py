import pytest
from selenium import webdriver
from pages.signin_page import SigninPage
from pages.signup_page import SignupPage
from pages.recipe_creation_page import RecipeCreationPage
from selenium.webdriver.chrome.options import Options
from data import existing_user_data


@pytest.fixture(scope='function')
def driver():
    selenoid_url = 'http://selenoid:4444/wd/hub'

    options = Options()
    options.set_capability('acceptInsecureCerts', True)
    
    options.set_capability('browserVersion', '128.0')
    options.set_capability('selenoid:options', {
        'enableVNC': True,
        'enableVideo': False
    })
    
    driver = webdriver.Remote(
        command_executor=selenoid_url,
        options=options  
    )
    
    yield driver
    driver.quit()

@pytest.fixture
def signin_page(driver):
    page = SigninPage(driver)
    return page

@pytest.fixture
def signup_page(driver):
    page = SignupPage(driver)
    return page

@pytest.fixture
def recipe_creation_page(driver):
    page = RecipeCreationPage(driver)
    return page

@pytest.fixture
def user_signin_fixture(signin_page):
    signin_page.sign_in(existing_user_data['username'], existing_user_data['password'])
    yield signin_page
    signin_page.sign_out()