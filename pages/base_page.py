from selenium.common import TimeoutException, StaleElementReferenceException, ElementClickInterceptedException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def wait_for_page_load(self):
        self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")

    def click_element(self, locator):
        for i in range(3):
            try:
                print(f"Clicking element: {locator}")
                element = self.wait.until(EC.element_to_be_clickable(locator))
                element.click()
                return

            except StaleElementReferenceException:
                print("Retrying click due to stale element...")

            except ElementClickInterceptedException:
                print("Click intercepted! so trying JS click")
                element = self.driver.find_element(*locator)
                self.driver.execute_script("arguments[0].click();", element)
                return

            except TimeoutException:
                raise Exception(f"Element not clickable {locator}")

    def send_keys(self, locator, value):
        for i in range(3):
            try:
                element = self.wait.until(EC.presence_of_element_located(locator))
                element.clear()
                element.send_keys(value)
                return

            except StaleElementReferenceException:
                print("Retrying send_keys due to stale element...")

            except TimeoutException:
                raise Exception(f"Not able to send values {locator}")


    def is_visible(self, locator):
        try:
            return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()
        except TimeoutException:
            print(f"{locator} is not visible")
            return False

    def is_enabled(self, locator):
        try:
            return self.wait.until(EC.presence_of_element_located(locator)).is_enabled()
        except TimeoutException:
            return False

    def get_text_function(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text