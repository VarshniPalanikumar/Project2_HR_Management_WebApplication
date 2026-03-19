from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class LoginPage(BasePage):
        USERNAME = (By.XPATH,"//input[@name='username']")
        PASSWORD = (By.XPATH,"//input[@name='password']")
        SUBMIT_BTN = (By.XPATH,"//button[@type='submit']")
        ERROR_MESSAGE =(By.XPATH,"//div[contains(@class,'oxd-alert-content--error')]//p[contains(@class,'oxd-alert-content-text')]")

        def enter_username(self,username):
            self.send_keys(self.USERNAME, username)

        def enter_password(self, password):
            self.send_keys(self.PASSWORD, password)

        def click_submit(self):
            self.click_element(self.SUBMIT_BTN)

        def error_message(self):
            element = self.wait.until(
                    EC.visibility_of_element_located(self.ERROR_MESSAGE))
            return element.text

        def is_error_message_displayed(self):
            return self.is_visible(self.ERROR_MESSAGE)

        def username_field_visibility(self):
            return self.is_visible(self.USERNAME)

        def username_field_is_enabled(self):
            return self.is_enabled(self.USERNAME)

        def password_field_visibility(self):
            return self.is_visible(self.PASSWORD)

        def password_field_is_enabled(self):
            return self.is_enabled(self.PASSWORD)

        def wait_for_login_page(self):
            self.wait.until(EC.url_contains("login"))
            self.is_visible(self.USERNAME)