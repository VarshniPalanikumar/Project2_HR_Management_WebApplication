import time

from selenium.webdriver.common.by import By
from selenium.common import TimeoutException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


from pages.base_page import BasePage


class LeaveAssignmentPage(BasePage):
    ENTITLEMENTS = (By.XPATH, "//nav[@aria-label='Topbar Menu']//li//span[normalize-space()='Entitlements']")
    ADD_ENTITLEMENTS_OPTION = (By.XPATH, "//a[normalize-space()='Add Entitlements']")
    ADD_LEAVE_TITLE = (By.XPATH, "//p[contains(@class,'orangehrm-main-title')]")
    EMPLOYEE_NAME = (By.XPATH, "//div[@class='oxd-autocomplete-wrapper']//input")
    LEAVE_TYPE = (By.XPATH,"//label[text()='Leave Type']/../following-sibling::div//div[contains(@class,'oxd-select-text--after')]")
    LEAVE_PERIOD = (By.XPATH, "//label[text()='Leave Period']/../following-sibling::div//div[contains(@class,'oxd-select-text--after')]")
    FROM_DATE = (By.XPATH, "//label[text()='From Date']//following::input[1]")
    TO_DATE = (By.XPATH, "//label[text()='To Date']//following::input")
    ENTITLEMENT_INPUT = (By.XPATH, "//label[text()='Entitlement']//following::input")
    ASSIGN_BUTTON = (By.XPATH, "//button[@type='submit']")
    ENTITLEMENT_CONFIRM = (By.XPATH, "//p[contains(@class,'oxd-text--card-title')]")
    CONFIRM_BUTTON = (By.XPATH, "//button[normalize-space()='Confirm']")
    ASSIGN_LEAVE_TAB = (By.XPATH,"//nav[@aria-label='Topbar Menu']//li//a[normalize-space()='Assign Leave']")
    ASSIGN_LEAVE_HEADER = (By.XPATH,"//h6[contains(@class,'orangehrm-main-title')]")
    COMMENTS = (By.XPATH, "//label[text()='Comments']//following::textarea")
    PARTIAL_DAYS = (By.XPATH, "(//label[normalize-space()='Partial Days']/ancestor::div[contains(@class,'oxd-input-group')]//div[contains(@class,'oxd-select-text')])[2]")
    DURATION = (By.XPATH, "//label[text()='Duration']/../following-sibling::div//div[contains(@class,'oxd-select-text--after')]")
    LEAVE_LIST_TAB  = (By.XPATH, "//nav[@aria-label='Topbar Menu']//li//a[normalize-space()='Leave List']")
    LEAVE_LIST_HEADER = (By.XPATH, "//h5[contains(@class,'table-filter-title')]")
    LEAVE_STATUS = (By.XPATH, "//label[text()='Show Leave with Status']/../following-sibling::div//div[contains(@class,'oxd-select-text--after')]")
    SEARCH_BUTTON = (By.XPATH, "//button[contains(@class,'oxd-button--secondary orangehrm')]")


    def select_dropdown_option(self, dropdown_locator, value):
        # click dropdown
        element = self.wait.until(EC.element_to_be_clickable(dropdown_locator))
        element.click()

        # select option
        option = (By.XPATH, f"//div[@role='listbox']//span[normalize-space()='{value}']")
        self.wait.until(EC.visibility_of_element_located(option))
        self.wait.until(EC.element_to_be_clickable(option)).click()

    def click_on_Entitlement_Tab(self):
        time.sleep(3)
        self.wait_for_page_load()
        self.click_element(self.ENTITLEMENTS)

    def click_on_Add_entitlement_option(self):
        self.click_element(self.ADD_ENTITLEMENTS_OPTION)

    def verify_header(self):
        return self.get_text_function(self.ADD_LEAVE_TITLE)

    def Choose_Add_to_Option(self, add_to_option):
        self.wait.until(EC.element_to_be_clickable((By.XPATH,f"//div[contains(@class,'oxd-radio-wrapper')]//label[text()='{add_to_option}']"))).click()

    def enter_Employee_name(self, name):
        self.send_keys(self.EMPLOYEE_NAME, name)
        suggestion = f"//div[@role='listbox']//span[contains(text(),'{name}')]"
        self.wait.until(EC.presence_of_element_located((By.XPATH, suggestion)))

        self.wait.until(EC.element_to_be_clickable((By.XPATH,suggestion))).click()

    def enter_Leave_type(self, leave_type):
        self.click_element(self.LEAVE_TYPE)
        suggestion = f"//div[@role='listbox']//span[contains(text(),'{leave_type}')]"
        self.wait.until(EC.presence_of_element_located((By.XPATH, suggestion)))
        self.wait.until(EC.element_to_be_clickable((By.XPATH,f"//div[@role='listbox']//span[text()='{leave_type}']"))).click()

    def enter_leave_period(self, leave_period):
        self.click_element(self.LEAVE_PERIOD)
        suggestion = f"//div[@role='listbox']//span[contains(text(),'{leave_period}')]"
        self.wait.until(EC.presence_of_element_located((By.XPATH, suggestion)))
        self.wait.until(EC.element_to_be_clickable((By.XPATH, f"//div[@role='listbox']//span[text()='{leave_period}']"))).click()

    def enter_entitlement(self, value):
        self.send_keys(self.ENTITLEMENT_INPUT, value)

    def enter_From_date(self, from_date):
        self.send_keys(self.FROM_DATE, from_date)
        date_field = self.wait.until(EC.visibility_of_element_located(self.FROM_DATE))
        date_field.click()
        date_field.send_keys(Keys.CONTROL + "a")
        date_field.send_keys(Keys.DELETE)
        date_field.send_keys(from_date)
        date_field.click()

    def enter_To_date(self, to_date):
        self.send_keys(self.TO_DATE, to_date)
        date_field = self.wait.until(EC.visibility_of_element_located(self.TO_DATE))
        date_field.click()
        date_field.send_keys(Keys.CONTROL + "a")
        date_field.send_keys(Keys.DELETE)
        date_field.send_keys(to_date)
        date_field.click()

    def click_Assign_button(self):
        self.click_element(self.ASSIGN_BUTTON)
        warnings = self.driver.find_elements(By.XPATH, "//p[contains(@class,'oxd-text--toast-message')]")
        if warnings:
            print("Warning appeared:", warnings[0].text)
        time.sleep(10)

    def verify_entitlement_confirmation_popup(self):
        return self.get_text_function(self.ENTITLEMENT_CONFIRM)

    def click_Confirm_button(self):
        self.click_element(self.CONFIRM_BUTTON)

    def click_on_AssignLeave_Tab(self):
        self.click_element(self.ASSIGN_LEAVE_TAB)

    def verify_Assign_leave_header(self):
        return self.get_text_function(self.ASSIGN_LEAVE_HEADER)

    def enter_Partial_days(self, partial_days):
        self.select_dropdown_option(self.PARTIAL_DAYS, partial_days)

    def enter_duration(self, duration):
        self.select_dropdown_option(self.DURATION, duration)

    def enter_Comments(self, comments):
        self.send_keys(self.COMMENTS, comments)

    def click_on_Leave_List_Tab(self):
        self.click_element(self.LEAVE_LIST_TAB)

    def verify_LeaveList_header(self):
        return self.get_text_function(self.LEAVE_LIST_HEADER)

    def enter_Leave_status(self, show_leave_with_status):
        self.click_element(self.LEAVE_STATUS)
        suggestion = f"//div[@role='listbox']//span[contains(text(),'{show_leave_with_status}')]"
        self.wait.until(EC.presence_of_element_located((By.XPATH, suggestion)))
        self.wait.until(EC.element_to_be_clickable((By.XPATH, f"//div[@role='listbox']//span[text()='{show_leave_with_status}']"))).click()

    def click_Search_button(self):
        self.click_element(self.SEARCH_BUTTON)
        self.wait.until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='row']"))
        )

    def verify_record(self, employee):
        self.wait.until(EC.visibility_of_element_located((By.XPATH, "//div[@class='oxd-table-body']")))
        # Wait until at least one row is present
        self.wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='oxd-table-body']//div[@role='row']")))

        # Get all rows
        rows = self.driver.find_elements(
            By.XPATH, "//div[@class='oxd-table-body']//div[@role='row']")

        parts = employee.lower().split()
        first_name = parts[0]
        last_name = parts[-1]
        for row in rows:
            row_text = " ".join(row.text.lower().split())
            if first_name in row_text and last_name in row_text:
                return True
        return False





