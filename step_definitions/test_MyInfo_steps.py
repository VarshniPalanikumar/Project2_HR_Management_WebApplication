import time

from  pytest_bdd import scenarios, given, when, then, parsers


from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from pages.my_info_page import My_InfoPage

scenarios("../features/MyInfo_MenuItems.feature")

@given("User launches OrangeHRM application")
def launch_app(driver):
    pass

@when(parsers.parse('User login with "{username}" and "{password}" and navigate to dashboard page'))
def validate_login(driver, username, password):
    login_page = LoginPage(driver)
    login_page.enter_username(username)
    login_page.enter_password(password)
    login_page.click_submit()
    assert "dashboard" in driver.current_url

@when("User clicks on My Info")
def Validate_Admin(driver):
    dashboard = DashboardPage(driver)
    dashboard.wait_for_dashboard_to_load()
    dashboard.click_My_Info()
    assert "viewPersonalDetails" in driver.current_url

@then("Verify Submenu items are displayed under My Info")
def VerifySubmenuItems(driver):
        my_info = My_InfoPage(driver)
        expected_menu = [
            "Personal Details",
            "Contact Details",
            "Emergency Contacts",
            "Dependents",
            "Immigration",
            "Job",
            "Salary",
            "Report-to",
            "Qualifications",
            "Memberships"
        ]

        actual_menu = my_info.get_myinfo_submenu_items()
        for item in expected_menu:
            assert item in actual_menu

@then("verify that submenu items should open the corresponding page when clicked")
def submenu_items_opened(driver):
    my_info = My_InfoPage(driver)
    expected_menu = [
        "Personal Details",
        "Contact Details",
        "Emergency Contacts",
        "Dependents",
        "Immigration",
        "Job",
        "Salary",
        "Report-to",
        "Qualifications",
        "Memberships"
    ]
    for item in expected_menu:
        my_info.get_menu_page_opened(item)
