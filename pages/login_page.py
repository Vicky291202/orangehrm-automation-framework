from selenium.webdriver.common.by import By
from utils.base_page import BasePage


class LoginPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    username_input = (By.NAME, "username")
    password_input = (By.NAME, "password")
    login_button = (By.XPATH, "//button[@type='submit']")

    def login(self, username, password):
        self.do_send_keys(self.username_input, username)
        self.do_send_keys(self.password_input, password)
        self.do_click(self.login_button)