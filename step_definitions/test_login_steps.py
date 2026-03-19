import time

from  pytest_bdd import scenarios, given, when, then, parsers

from pages.admin_page import AdminPage
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utils.excel_reader import get_login_data

scenarios("../features/Orange_HRM.feature")

@given("User launches OrangeHRM application")
def launch_app(driver):
    pass


@when("User logs in with credentials from Excel")
def login_multiple_users(driver):
    # login_page = LoginPage(driver)
    # dashboard = DashboardPage(driver)
    # test_data = get_login_data()
    #
    # for data in test_data:
    #     login_page.enter_username(data["username"])
    #     login_page.enter_password(data["password"])
    #     login_page.click_submit()
    #     if data["expected_result"]=="valid":
    #         assert dashboard.is_Dashboard_visible(), f"Login failed for {data['username']}"
    #         time.sleep(5)
    #         dashboard.logout()
    #     else:
    #         error=login_page.error_message()
    #         time.sleep(5)
    #         assert "Invalid" in error
    test_data = get_login_data()

    for data in test_data:
        login = LoginPage(driver)
        dashboard = DashboardPage(driver)

        login.enter_username(data["username"])
        login.enter_password(data["password"])
        login.click_submit()

        if data["expected_result"] == "valid":
            dashboard.wait_for_dashboard_to_load()
            assert dashboard.is_Dashboard_visible(), f"Login failed for {data['username']}"
            dashboard.logout()
            login.wait_for_login_page()

        else:
            login.wait_for_login_page()
            error = login.error_message()
            print(f"Login failed for {data['username']} with error: {error}")
            assert "Invalid" in error

@then("System should validate login result correctly")
def validate_login_result(driver):
    pass

@then("Homepage should successfully")
def validate_Homepage(driver):
    assert "OrangeHRM" in driver.title
    assert "404" not in driver.page_source

@then("Username field is visible")
def verify_username_field(driver):
    login_page = LoginPage(driver)
    assert login_page.username_field_visibility(), "Username field is not visible"
    assert login_page.username_field_is_enabled(), "Username field is not enabled"

@then("Password field is visible")
def verify_password_field(driver):
    login_page = LoginPage(driver)
    assert login_page.password_field_visibility(), "Password field is not visible"
    assert login_page.password_field_is_enabled(), "Password field is not enabled"

# @when("User logs in and verifys visibiliy of main menu items")
# def verify_visibility_of_main_menu_items(driver):
#     login_page = LoginPage(driver)
#     dashboard = DashboardPage(driver)
#     test_data = get_login_data()
#
#     for data in test_data:
#         login_page.enter_username(data["username"])
#         login_page.enter_password(data["password"])
#         login_page.click_submit()
#         if data["expected_result"] == "valid":
#             dashboard = DashboardPage(driver)
#             dashboard.wait_for_dashboard_to_load()
#
#             # assert "dashboard" in driver.title
#             expected_menus = ["Admin","PIM","Leave","Time","Recruitment","My Info","Performance","Dashboard"]
#             assert dashboard.validate_actual_expected_menus(expected_menus), "Menu items do not match"
#             dashboard.logout()
#         else:
#             error = login_page.error_message()
#             time.sleep(5)
#             assert "Invalid" in error

@when("User logs in and verifys visibiliy of main menu items")
def verify_visibility_of_main_menu_items(driver):
    login_page = LoginPage(driver)
    dashboard = DashboardPage(driver)
    test_data = get_login_data()

    for data in test_data:
        login_page.enter_username(data["username"])
        login_page.enter_password(data["password"])
        login_page.click_submit()

        if data["expected_result"] == "valid":
            dashboard.wait_for_dashboard_to_load()

            expected_menus = ["Admin","PIM","Leave","Time","Recruitment","My Info","Performance","Dashboard"]

            actual_menus = dashboard.menu_items_visible()

            for menu in expected_menus:
                assert menu in actual_menus, f"{menu} not found"
            dashboard.logout()

        else:
            error = login_page.error_message()
            assert "Invalid" in error, f"Expected error not found. Got: '{error}'"












