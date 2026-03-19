
from  pytest_bdd import scenarios, given, when, then, parsers

from pages.claim_page import ClaimPage
from pages.dashboard_page import DashboardPage
from pages.leave_assignment_page import LeaveAssignmentPage

from pages.login_page import LoginPage


scenarios("../features/Leave1_Assignment.feature")

@given("User launches OrangeHRM application")
def launch_app():
    pass

@when(parsers.parse('User login with "{username}" and "{password}" and navigate to dashboard page'))
def validate_login(driver, username, password):
    login_page = LoginPage(driver)
    login_page.enter_username(username)
    login_page.enter_password(password)
    login_page.click_submit()
    assert "dashboard" in driver.current_url

@when("User clicks on Leave")
def Validate_Click_leave(driver):
    dashboard = DashboardPage(driver)
    dashboard.wait_for_dashboard_to_load()
    dashboard.click_leave()
    assert "leave" in driver.current_url

@when("User is on Add leave entitlement page")
def validate_AddEntitlement(driver):
    leave1 = LeaveAssignmentPage(driver)
    leave1.click_on_Entitlement_Tab()
    leave1.click_on_Add_entitlement_option()
    expected_title= leave1.verify_header()
    assert expected_title == "Add Leave Entitlement"

@when("User assigns leave entitlements with following details")
def add_entitlement(driver, datatable):
    leave1 = LeaveAssignmentPage(driver)
    headers = datatable[0]

    for row in datatable[1:]:
        data = dict(zip(headers, row))

        leave1.Choose_Add_to_Option(data["add_to_option"])
        leave1.enter_Employee_name(data["employee"])
        leave1.enter_Leave_type(data["leave_type"])
        # leave1.enter_leave_period(data["leave_period"])
        leave1.enter_entitlement(data["entitlement"])
        leave1.click_Assign_button()

@then("Leave entitlement should be successfully created")
def validate_leave_entitlement(driver):
    leave1 = LeaveAssignmentPage(driver)
    expected = leave1.verify_entitlement_confirmation_popup()
    assert expected == "Updating Entitlement"
    leave1.click_Confirm_button()

@when("User is on Assign Leave page")
def validate_Assign(driver):
    leave1 = LeaveAssignmentPage(driver)
    leave1.click_on_AssignLeave_Tab()
    expected_title = leave1.verify_Assign_leave_header()
    assert expected_title == "Assign Leave"

@when("User assign leave to an employee with following details")
def validate_AssignLeave(driver, datatable):
    leave1 = LeaveAssignmentPage(driver)
    headers = datatable[0]

    for row in datatable[1:]:
        data = dict(zip(headers, row))
        leave1.enter_Employee_name(data["employee"])
        leave1.enter_Leave_type(data["leave_type"])
        leave1.enter_From_date(data["from_date"])
        leave1.enter_To_date(data["to_date"])
        # leave1.enter_Partial_days(data["partial_days"])
        # leave1.enter_duration(data["duration"])
        leave1.enter_Comments(data["comments"])
        leave1.click_Assign_button()

@when("User is on Leave List page")
def validate_LeaveList(driver):
    leave1 = LeaveAssignmentPage(driver)
    leave1.click_on_Leave_List_Tab()
    expected_title = leave1.verify_LeaveList_header()
    assert expected_title == "Leave List"


@when("User enters the following details in leave list page")
def validate_data_LeaveList(driver, datatable):
    leave1 = LeaveAssignmentPage(driver)
    headers = datatable[0]

    for row in datatable[1:]:
        data = dict(zip(headers, row))

        leave1.enter_From_date(data["from_date"])
        leave1.enter_To_date(data["to_date"])
        leave1.enter_Leave_status(data["show_leave_with_status"])
        leave1.enter_Leave_type(data["leave_type"])
        leave1.enter_Employee_name(data["employee"])
        leave1.click_Search_button()

@then("The assigned leave should appear in the leave records")
def validate_AssignedLeave_under_record(driver, datatable):
    leave1 = LeaveAssignmentPage(driver)
    headers = datatable[0]

    for row in datatable[1:]:
        data = dict(zip(headers, row))
        assert leave1.verify_record(data["employee"]), f"{data['employee']} not found in table"


    # leave.enter_From_date(data["from_date"])
        # leave.enter_To_date(data["to_date"])
        # leave.enter_Partial_days(data["partial_days"])
        # leave.enter_duration(data["duration"])
        # leave.enter_Comments(data["comments"])
        # leave.click_on_Assign_leave()