Feature: Assign leave to an employee

 #Leave assigned for the below mentioned employee and for the date. Before running this case please change the employeename or date

  Scenario: Add entitlement, assign leave and verify leave record
    Given User launches OrangeHRM application
    When User login with "Admin" and "admin123" and navigate to dashboard page
    And User clicks on Leave

    And User is on Add leave entitlement page
    And User assigns leave entitlements with following details
      | add_to_option       | employee     | leave_type        | entitlement |
      | Individual Employee | Radha  Gupta | CAN - Bereavement |  5          |
    Then Leave entitlement should be successfully created

    When User is on Assign Leave page
    And User assign leave to an employee with following details
      | employee     | leave_type        | from_date  | to_date    | partial_days |  comments       |
      | Radha  Gupta | CAN - Bereavement | 2026-20-03 | 2026-20-03 | All Days     |  leave assigned |

    When User is on Leave List page
    And User enters the following details in leave list page
      | from_date  | to_date    | show_leave_with_status | leave_type        | employee     |
      | 2026-20-03 | 2026-20-03 | Scheduled              | CAN - Bereavement | Radha  Gupta |
    Then The assigned leave should appear in the leave records
      | employee     |
      | Radha  Gupta |