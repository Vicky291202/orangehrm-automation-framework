from selenium.webdriver.common.by import By
from utils.base_page import BasePage


class DashboardPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    profile_icon = (By.XPATH, "//span[@class='oxd-userdropdown-tab']")
    logout_button = (By.XPATH, "//a[text()='Logout']")

    def logout(self):
        self.do_click(self.profile_icon)
        self.do_click(self.logout_button)