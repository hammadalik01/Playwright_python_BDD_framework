Feature: License Management

  Scenario: Verify Successful License Creation
    Given the admin is logged in and ready to manage licenses
    When the admin navigates to the Licenses page
    And the admin adds a new license
    Then the license creation success message "Successfully Saved" should be displayed

  Scenario: Verify Successful License Update
    Given the admin is logged in and ready to manage licenses
    When the admin navigates to the Licenses page
    And the admin updates the existing license
    Then the updated license should be displayed

  Scenario: Verify Successful License Deletion
    Given the admin is logged in and ready to manage licenses
    When the admin navigates to the Licenses page
    And the admin deletes the existing license
    Then the license deletion success message "Successfully Deleted" should be displayed