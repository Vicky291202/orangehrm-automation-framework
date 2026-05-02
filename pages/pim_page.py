from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PIMPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

        # Menu
        self.pim_menu = (By.XPATH, "//span[text()='PIM']")

        # Add Employee
        self.add_employee_btn = (By.XPATH, "//a[text()='Add Employee']")
        self.first_name = (By.NAME, "firstName")
        self.last_name = (By.NAME, "lastName")
        self.save_btn = (By.XPATH, "//button[@type='submit']")

        # Employee List
        self.employee_list_tab = (By.XPATH, "//a[text()='Employee List']")
        self.search_box = (By.XPATH, "//input[@placeholder='Type for hints...']")
        self.search_btn = (By.XPATH, "//button[@type='submit']")

        # Table
        self.rows = (By.XPATH, "//div[@role='row']")

        # Delete
        self.delete_icon = (By.XPATH, "(//button[@type='button']//i[contains(@class,'trash')])[1]")

        # Confirm modal
        self.confirm_delete_btn = (By.XPATH, "//button[normalize-space()='Yes, Delete']")

    # -----------------------
    # Navigation
    # -----------------------
    def open_pim(self):
        self.wait.until(EC.element_to_be_clickable(self.pim_menu)).click()

    def click_add_employee(self):
        self.wait.until(EC.element_to_be_clickable(self.add_employee_btn)).click()

    def go_to_employee_list(self):
        self.wait.until(EC.element_to_be_clickable(self.employee_list_tab)).click()

    # -----------------------
    # Add Employee
    # -----------------------
    def add_employee(self, first, last):
        self.wait.until(EC.visibility_of_element_located(self.first_name)).send_keys(first)
        self.driver.find_element(*self.last_name).send_keys(last)

        self.wait.until(EC.element_to_be_clickable(self.save_btn)).click()

        # Wait until redirect happens
        self.wait.until(EC.url_contains("viewPersonalDetails"))

    # -----------------------
    # Search
    # -----------------------
    def search_employee(self, name):
        box = self.wait.until(EC.visibility_of_element_located(self.search_box))
        box.clear()
        box.send_keys(name)

        self.wait.until(EC.element_to_be_clickable(self.search_btn)).click()

        # Wait for results refresh
        self.wait.until(EC.presence_of_all_elements_located(self.rows))

    # -----------------------
    # Verify
    # -----------------------
    def is_employee_present(self, name):
        rows = self.wait.until(EC.presence_of_all_elements_located(self.rows))

        for i in range(len(rows)):
            try:
                rows = self.driver.find_elements(*self.rows)  # REFRESH → avoid stale
                if name.lower() in rows[i].text.lower():
                    return True
            except:
                continue

        return False

    # -----------------------
    # Delete (FINAL FIX)
    # -----------------------
    def delete_employee(self, name):
        rows = self.wait.until(EC.presence_of_all_elements_located(self.rows))

        for i in range(len(rows)):
            try:
                rows = self.driver.find_elements(*self.rows)  # refresh

                if name.lower() in rows[i].text.lower():

                    # Click delete icon inside that row
                    delete_btn = rows[i].find_element(
                        By.XPATH, ".//button[.//i[contains(@class,'trash')]]"
                    )
                    self.driver.execute_script("arguments[0].click();", delete_btn)

                    # WAIT for modal and click YES DELETE
                    confirm_btn = self.wait.until(
                        EC.element_to_be_clickable(self.confirm_delete_btn)
                    )
                    confirm_btn.click()

                    # Wait until row disappears
                    self.wait.until_not(
                        EC.text_to_be_present_in_element(
                            (By.XPATH, "//body"), name
                        )
                    )

                    return True

            except Exception as e:
                continue

        return False