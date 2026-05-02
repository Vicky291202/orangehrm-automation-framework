from config.config import BASE_URL, USERNAME, PASSWORD
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


def test_login_logout_orangehrm(driver):
    driver.get(BASE_URL)

    login_page = LoginPage(driver)
    login_page.login(USERNAME, PASSWORD)

    assert "dashboard" in driver.current_url

    dashboard = DashboardPage(driver)
    dashboard.logout()

    assert "login" in driver.current_url