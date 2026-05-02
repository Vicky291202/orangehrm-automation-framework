import time
from pages.login_page import LoginPage
from pages.pim_page import PIMPage
from config.config import BASE_URL, USERNAME, PASSWORD


def test_add_search_delete_employee(driver):
    driver.get(BASE_URL)

    login_page = LoginPage(driver)
    login_page.login(USERNAME, PASSWORD)

    pim = PIMPage(driver)

    # Open PIM
    pim.open_pim()

    # Add Employee
    pim.click_add_employee()

    first_name = "Test"
    last_name = str(int(time.time()))
    full_name = first_name + " " + last_name

    pim.add_employee(first_name, last_name)

    # Go to Employee List
    pim.open_pim()
    pim.go_to_employee_list()

    # Search
    pim.search_employee(first_name)

    assert pim.is_employee_present(first_name)

    # Delete (FIXED)
    assert pim.delete_employee(first_name)