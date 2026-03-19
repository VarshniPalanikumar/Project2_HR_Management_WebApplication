from selenium.webdriver.common.by import By

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage

class ClaimPage(BasePage):

    EMPLOYEE_CLAIM_HEADER = (By.XPATH,"//h5[contains(@class,'filter-title')]")
    ASSIGN_CLAIM_BUTTON = (By.XPATH,"//button[normalize-space()='Assign Claim']")
    EMPLOYEE_NAME = (By.XPATH, "//div[@class='oxd-autocomplete-wrapper']//input")
    EVENT_ICON = (By.XPATH,"//label[text()='Event']/../following-sibling::div//div[contains(@class,'oxd-select-text--after')]")
    CURRENCY_ICON = (By.XPATH,"//label[text()='Currency']/../following-sibling::div//div[contains(@class,'oxd-select-text--after')]")
    REMARKS = (By.XPATH,"//label[text()='Remarks']//following::textarea")
    CREATE_BUTTON = (By.XPATH,"//button[@type='submit']")
    SUBMIT_BUTTON = (By.XPATH,"//button[contains(@class,'-button--secondary orangehrm-sm-button')]")
    SEARCH_BUTTON = (By.XPATH,"//button[contains(@class,'oxd-button--secondary orangehrm-left-space')]")
    BACK_BUTTON = (By.XPATH,"//button[contains(@class,'orangehrm-sm-button')]")
    EVENT_NAME = (By.XPATH,"//label[text()='Event Name']/../following-sibling::div//div[contains(@class,'oxd-select-text--after')]")

    def Employee_Claims_Header_isvisible(self):
        self.is_visible(self.EMPLOYEE_CLAIM_HEADER)

    def wait_for_claim_load(self):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.EMPLOYEE_CLAIM_HEADER)
        )

    def click_on_Assign_claim_button(self):
        self.click_element(self.ASSIGN_CLAIM_BUTTON)

    def enter_Employee_name(self, name):
        self.send_keys(self.EMPLOYEE_NAME, name)
        self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, f"//div[@role='listbox']//span[normalize-space()='{name}']"))).click()

    def select_Event_option(self,option):
        self.click_element(self.EVENT_ICON)
        self.wait.until(EC.element_to_be_clickable((By.XPATH,f"//div[@role='listbox']//span[normalize-space()='{option}']"))).click()

    def select_Currency_option(self,currency):
        self.click_element(self.CURRENCY_ICON)
        self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, f"//div[@role='listbox']//span[normalize-space()='{currency}']"))).click()

    def Remarks_area(self,value):
        self.send_keys(self.REMARKS,value)

    def click_on_create_button(self):
        self.click_element(self.CREATE_BUTTON)

    def click_on_submit_button(self):
        self.click_element(self.SUBMIT_BUTTON)

    def click_on_back_button(self):
        self.click_element(self.BACK_BUTTON)

    def select_EventName_option(self,event_name):
        self.click_element(self.EVENT_NAME)
        self.wait.until(EC.element_to_be_clickable((By.XPATH,f"//div[@role='listbox']//span[normalize-space()='{event_name}']"))).click()

    def click_on_search_button(self):
        self.click_element(self.SEARCH_BUTTON)
        self.wait.until(EC.visibility_of_element_located((By.XPATH,"//div[@role='table']")))

    def verify_new_claim_under_EmployeeClaims(self, employee_name):
        # Wait for table body to load
         self.wait.until(EC.visibility_of_element_located((By.XPATH, "//div[@class='oxd-table-body']")))
         # Wait until at least one row is present
         self.wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class='oxd-table-body']//div[@role='row']")))
         # Get all rows
         rows = self.driver.find_elements(By.XPATH, "//div[@class='oxd-table-body']//div[@role='row']")
         parts = employee_name.lower().split()
         first_name = parts[0]
         last_name = parts[-1]
         for row in rows:
             row_text = " ".join(row.text.lower().split())
             if first_name in row_text and last_name in row_text:
                 return True

         return False









