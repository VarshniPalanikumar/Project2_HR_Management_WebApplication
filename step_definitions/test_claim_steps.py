
from  pytest_bdd import scenarios, given, when, then, parsers

from pages.claim_page import ClaimPage
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage


scenarios("../features/Claim_Request.feature")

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

@when("User clicks on Claim")
def validate_claim(driver):
    dashboard = DashboardPage(driver)
    dashboard.wait_for_dashboard_to_load()
    dashboard.click_Claim()
    assert "claim" in driver.current_url

@when("User creates new claim to an employee")
def validate_claim_request(driver, datatable):
    claim = ClaimPage(driver)
    claim.Employee_Claims_Header_isvisible()
    claim.click_on_Assign_claim_button()
    assert "assignClaim" in driver.current_url
    headers = datatable[0]
    for row in datatable[1:]:
        data = dict(zip(headers, row))
        claim.enter_Employee_name(data["employee_name"])
        claim.select_Event_option(data["event_name"])
        claim.select_Currency_option(data["currency"])
        claim.Remarks_area(data["remarks"])
        claim.click_on_create_button()
        claim.click_on_submit_button()
        claim.click_on_back_button()

@when("Search for the created claim under Employee Claims")
def search_for_employee_claim(driver, datatable):
    claim = ClaimPage(driver)
    claim.wait_for_claim_load()
    assert "viewAssignClaim" in driver.current_url
    headers = datatable[0]
    for row in datatable[1:]:
        data = dict(zip(headers, row))
        claim.enter_Employee_name(data["employee_name"])
        claim.select_EventName_option(data["event_name"])
        claim.click_on_search_button()


@then("Request should be listed in the user's claim history")
def verify_new_claim_is_listed(driver, datatable):
    claim = ClaimPage(driver)
    headers = datatable[0]
    for row in datatable[1:]:
        data = dict(zip(headers, row))
        assert claim.verify_new_claim_under_EmployeeClaims(data["employee_name"]), f"{data['employee_name']} not found in table"

