Feature: Add new user details and login

# For the new username which is mentioned here - user is already created.
# So while running the program newly pls change the username to OrangeTest500 or OrangeTest3222 and run the test

   Scenario: Create a new user and validate login
     Given User launches OrangeHRM application
     When User login with "Admin" and "admin123" and navigate to dashboard page
     And User clicks on Admin Menu
     And User creates new user with valid details
        | user_role | employee    | status   | new_username   | password      | confirm_password |
        | Admin     | Orange Test | Enabled  | OrangeTest1376 | Asdfghjkl@121 | Asdfghjkl@121    |
     Then Verify System Users header is displayed under User Management section
     Then The newly created user should be displayed in the admin user list
         | new_username   | user_role | employee     | status  |
         | OrangeTest1376 | Admin     | Orange Test  | Enabled |


   Scenario: Verify "Forgot Password" link functionality
     Given User launches OrangeHRM application
     When User click on Forget Password link
     And Enter username in textbox whose password to be changed
     Then Verify "Reset Password link sent successfully" message is displayed



