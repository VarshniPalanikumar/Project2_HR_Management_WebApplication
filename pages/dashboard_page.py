from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class DashboardPage(BasePage):
    DASHBOARD_TEXT = (By.XPATH, "//h6[normalize-space()='Dashboard']")
    IMAGE = (By.XPATH,"//div[@class='oxd-topbar-header-userarea']//img")
    LOGOUT = (By.XPATH,"//a[text()='Logout']")
    MENU = (By.XPATH,"//div[@class='oxd-sidepanel-body']//ul//li")
    ADMIN_MENU = (By.XPATH,"//div[@class='oxd-sidepanel-body']//ul//li//span[text()='Admin']")
    MY_INFO = (By.XPATH,"//div[@class='oxd-sidepanel-body']//ul//li//span[text()='My Info']")
    CLAIM_MENU = (By.XPATH,"//div[@class='oxd-sidepanel-body']//ul//li//span[text()='Claim']")
    LEAVE_MENU = (By.XPATH,"//div[@class='oxd-sidepanel-body']//ul//li//span[text()='Leave']")

    def is_Dashboard_visible(self):
        return self.is_visible(self.DASHBOARD_TEXT)

    def wait_for_dashboard_to_load(self):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.MENU)
        )

    def logout(self):
        self.click_element(self.IMAGE)
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.LOGOUT))
        self.click_element(self.LOGOUT)
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, "//input[@name='username']"))
        )

    def menu_items_visible(self):
        elements = self.wait.until(
            EC.visibility_of_all_elements_located(self.MENU))
        actual_menus = []
        for el in range(8):
            actual_menus.append(elements[el].text.strip())
        print("Menus:", actual_menus)
        return actual_menus

    def click_menu(self):
        self.click_element(self.ADMIN_MENU)

    def click_My_Info(self):
        self.click_element(self.MY_INFO)

    def click_Claim(self):
        self.click_element(self.CLAIM_MENU)

    def click_leave(self):
        self.click_element(self.LEAVE_MENU)
        self.wait_for_page_load()





