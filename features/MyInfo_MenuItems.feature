Feature: Validate the presence of menu items under My Info


  Scenario: Verify Submenu items under MyInfo
    Given User launches OrangeHRM application
    When User login with "Admin" and "admin123" and navigate to dashboard page
    And  User clicks on My Info
    Then Verify Submenu items are displayed under My Info


  Scenario: submenu items should open the corresponding page when clicked
    Given User launches OrangeHRM application
    When User login with "Admin" and "admin123" and navigate to dashboard page
    And  User clicks on My Info
    Then verify that submenu items should open the corresponding page when clicked

