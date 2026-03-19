from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage

class AdminPage(BasePage):
    ADD_BUTTON = (By.XPATH,"//button[text()=' Add ']")
    ADD_USER = (By.XPATH,"//h6[contains(@class,'orangehrm-main-title')]")
    USER_ROLE_ICON = (By.XPATH,"//label[text()='User Role']/../following-sibling::div//div[contains(@class,'oxd-select-text--after')]")
    #USER_ROLE_OPTION = (By.XPATH,f"//div[@role='listbox']//span[normalize-space()='{option}']")
    EMPLOYEE_NAME = (By.XPATH,"//div[@class='oxd-autocomplete-wrapper']//input")
    #//label[text()='Employee Name']/../following-sibling::div//div[contains(@class,'oxd-autocomplete-text-input--active')]
    STATUS_ICON = (By.XPATH,"//label[text()='Status']/../following-sibling::div//div[contains(@class,'oxd-select-text--after')]")
    USERNAME = (By.XPATH,"//label[text()='Username']//following::input[1]")
    PASSWORD = (By.XPATH,"//label[text()='Password']//following::input[@type='password'][1]")
    CONFIRM_PASSWORD = (By.XPATH,"//label[text()='Confirm Password']//following::input[@type='password']")
    SAVE_BUTTON =(By.XPATH,"//div[@class='oxd-form-actions']//button[normalize-space()='Save']")
    SYSTEM_USERS_HEADER=(By.XPATH,"//h5[normalize-space()='System Users']")
    SEARCH_BUTTON = (By.XPATH,"//button[@type='submit']")
    FORGOT_PASSWORD = (By.XPATH,"//div[@class='orangehrm-login-forgot']//p")
    RESET_PASSWORD_HEADER = (By.XPATH,"//div[@class='orangehrm-card-container']//h6")
    RESET_PWD_BUTTON = (By.XPATH,"//div[contains(@class,'forgot-password-button')]//button[@type='submit']")

    def click_add_button(self):
        self.click_element(self.ADD_BUTTON)

    def verify_add_user_title(self):
        self.is_visible(self.ADD_USER)

    def select_user_role(self,role):
        self.click_element(self.USER_ROLE_ICON)
        self.wait.until(EC.element_to_be_clickable((By.XPATH,f"//div[@role='listbox']//span[normalize-space()='{role}']"))).click()

    def enter_Employee_name(self, name):
        self.send_keys(self.EMPLOYEE_NAME, name)
        self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, f"//div[@role='listbox']//span[normalize-space()='{name}']"))).click()

    def select_status(self,staus_value):
        self.click_element(self.STATUS_ICON)
        self.wait.until(EC.element_to_be_clickable((By.XPATH,f"//div[@role='listbox']//span[normalize-space()='{staus_value}']"))).click()

    def enter_username_for_new_user(self, user):
        self.send_keys(self.USERNAME, user)

    def enter_password_for_new_user(self, password):
        self.send_keys(self.PASSWORD, password)

    def enter_confirm_password(self, confirm_pwd):
        self.send_keys(self.CONFIRM_PASSWORD, confirm_pwd)

    def click_on_save_button(self):
        self.click_element(self.SAVE_BUTTON)

    def Verify_created_user_is_displayed_under_records(self, new_username):
        return self.wait.until(EC.visibility_of_element_located((By.XPATH, f"//div[@role='row']//div[normalize-space()='{new_username}']"))).is_displayed()

    def verify_system_user_header_is_displayed(self):
        return self.get_text_function(self.SYSTEM_USERS_HEADER)

    def click_on_search_button(self):
        self.click_element(self.SEARCH_BUTTON)

    def verify_new_user_under_systemUser(self, new_username):
        self.wait_for_page_load()
        return self.wait.until(EC.visibility_of_element_located((By.XPATH,f"(//div[@role='rowgroup']//div[normalize-space()='{new_username}'])[1]"))).is_displayed()

    def click_on_Forgot_Password(self):
        self.click_element(self.FORGOT_PASSWORD)

    def verify_Reset_Password_header_is_displayed(self):
        return self.is_visible(self.RESET_PASSWORD_HEADER)

    def enter_username_forgotPwd_popup(self, uname):
        self.send_keys(self.USERNAME, uname)

    def click_on_Reset_Password(self):
        self.click_element(self.RESET_PWD_BUTTON)

    def get_header_message(self):
        return self.get_text_function(self.RESET_PASSWORD_HEADER)

