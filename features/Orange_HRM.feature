Feature: Login Functionality with Multiple Credentials

  Scenario: Validate login using data from Excel
    Given User launches OrangeHRM application
    When User logs in with credentials from Excel
    Then System should validate login result correctly


  Scenario: Validate that the home URL is accessible
    Given User launches OrangeHRM application
    Then Homepage should successfully


  Scenario: Validate the username and password fields are visible and enabled
    Given User launches OrangeHRM application
    Then Username field is visible
    Then Password field is visible


  Scenario: Verify visibility and clickability of main menu items after login
    Given User launches OrangeHRM application
    When User logs in and verifys visibiliy of main menu items



