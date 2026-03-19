Feature: Initiate claim request

#Multiple claim can be created for an employee so employee name can be changed or same name can be used
  Scenario: Verify Claim menu and create new claim to an employee
    Given User launches OrangeHRM application
    When User login with "Admin" and "admin123" and navigate to dashboard page
    And User clicks on Claim
    And User creates new claim to an employee
      | employee_name        | event_name    | currency     | remarks       |
      | Timothy Lewis Amiano | Accommodation | Albanian Lek | claim created |
    And Search for the created claim under Employee Claims
      | employee_name        | event_name    |
      | Timothy Lewis Amiano | Accommodation |
    Then Request should be listed in the user's claim history
      | employee_name        |
      | Timothy Lewis Amiano |
