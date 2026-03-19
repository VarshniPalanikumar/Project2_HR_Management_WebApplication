import time

from  pytest_bdd import scenarios, given, when, then, parsers

from pages.admin_page import AdminPage
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utils.excel_reader import get_login_data
scenarios("../features/Admin_new_user.feature")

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

@when("User clicks on Admin Menu")
def Validate_Admin(driver):
    dashboard = DashboardPage(driver)
    dashboard.wait_for_dashboard_to_load()
    dashboard.click_menu()
    assert "admin" in driver.current_url

@when("User creates new user with valid details")
def create_new_user(driver, datatable):
    admin = AdminPage(driver)
    headers = datatable[0]
    admin.click_add_button()
    admin.verify_add_user_title()

    for row in datatable[1:]:
        data = dict(zip(headers, row))
        admin.select_user_role(data["user_role"])
        admin.enter_Employee_name(data["employee"])
        admin.select_status(data["status"])
        admin.enter_username_for_new_user(data["new_username"])
        admin.enter_password_for_new_user(data["password"])
        admin.enter_confirm_password(data["confirm_password"])
        admin.click_on_save_button()
        time.sleep(10)


@then("Newly added user is displayed under records")
def Verify_new_user_is_displayed_under_records(driver, datatable):
    admin = AdminPage(driver)
    headers = datatable[0]
    for row in datatable[1:]:
        data = dict(zip(headers, row))
        created_user = admin.Verify_created_user_is_displayed_under_records(data["new_username"])
        assert created_user

@then("Verify System Users header is displayed under User Management section")
def verify_system_user_header(driver):
    # admin = AdminPage(driver)
    # text = admin.verify_system_user_header_is_displayed()
    time.sleep(5)
    assert "viewSystemUsers" in driver.current_url

@then("The newly created user should be displayed in the admin user list")
def verify_new_user_is_displayed(driver, datatable):
    admin = AdminPage(driver)
    headers = datatable[0]
    for row in datatable[1:]:
        data = dict(zip(headers, row))
        admin.enter_username_for_new_user(data["new_username"])
        admin.select_user_role(data["user_role"])
        admin.enter_Employee_name(data["employee"])
        admin.select_status(data["status"])
        admin.click_on_search_button()
        time.sleep(4)
        text1 =  admin.verify_new_user_under_systemUser(data["new_username"])
        assert text1

@when("User click on Forget Password link")
def click_forget_password_link(driver):
    admin = AdminPage(driver)
    admin.click_on_Forgot_Password()
    assert "requestPasswordResetCode" in driver.current_url

@when("Enter username in textbox whose password to be changed")
def enter_username_and_click_Reset(driver):
    admin = AdminPage(driver)
    assert admin.verify_Reset_Password_header_is_displayed()
    admin.enter_username_forgotPwd_popup("test_qa")
    admin.click_on_Reset_Password()
    assert "sendPasswordReset" in driver.current_url


@then(parsers.parse('Verify "{message}" message is displayed'))
def verify_message_is_displayed(driver, message):
    admin = AdminPage(driver)
    header_message = admin.get_header_message()
    assert message == header_message, "Password reset mail not sent!"









