from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage

class My_InfoPage(BasePage):
    # SUB_MENU_ITEMS = (By.XPATH,"//div[@class='orangehrm-tabs']//div//a")

    def get_myinfo_submenu_items(self):
        elements = self.wait.until(EC.presence_of_all_elements_located((By.XPATH,"//div[@class='orangehrm-tabs']//div//a")))
        menu_items = []
        for el in elements:
            menu_items.append(el.text)
        return menu_items

    def get_menu_page_opened(self,item):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, f"//div[@class='orangehrm-tabs']//div//a[text()='{item}']"))).click()
        menu_name=item.replace("-", " ")
        header = self.wait.until(EC.visibility_of_element_located((By.XPATH,"(//h6[contains(@class,'orangehrm-main-title')])[1]"))).text
        assert menu_name in header




