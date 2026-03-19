import pytest
import allure
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions



def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="browser: chrome, firefox, edge"
    )


@pytest.fixture
def driver(request):

    browser = request.config.getoption("--browser")


    allure.dynamic.parameter("Browser", browser)

    if browser == "chrome":
        options = ChromeOptions()
        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False
        }

        options.add_experimental_option("prefs", prefs)

        options.add_argument("--start-maximized")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )

    elif browser == "edge":
        options = EdgeOptions()
        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False
        }

        options.add_experimental_option("prefs", prefs)

        options.add_argument("--disable-notifications")
        options.add_argument("--start-maximized")
        driver = webdriver.Edge(options=options)

    elif browser == "firefox":
        options = FirefoxOptions()
        options.set_preference("signon.rememberSignons", False)
        options.set_preference("signon.autofillForms", False)

        options.set_preference("signon.management.page.breach-alerts.enabled", False)
        driver = webdriver.Firefox(options=options)
        driver.maximize_window()

    else:
        raise Exception(f"Browser not supported: {browser}")

    driver.get("https://opensource-demo.orangehrmlive.com/")


    yield driver

    driver.quit()