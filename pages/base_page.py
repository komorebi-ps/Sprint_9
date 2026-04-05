from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from pathlib import Path
import os


class BasePage:
    
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 15
        self.wait = WebDriverWait(self.driver, self.timeout)

    def go_to_url(self, url):
        self.driver.get(url)

    def find_element_with_wait(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)
    
    def click_on_element(self, locator):
        self.wait.until(expected_conditions.element_to_be_clickable(locator))
        self.driver.find_element(*locator).click()   

    def add_text_to_input(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)

    def get_text_from_element(self, locator):
        return self.find_element_with_wait(locator).text    

    def send_file(self, locator, file_path):
        self.wait.until(expected_conditions.presence_of_element_located(locator))
        file_input = self.driver.find_element(*locator)
        full_path = os.path.join('/tests', file_path)
        file_input.send_keys(full_path)


