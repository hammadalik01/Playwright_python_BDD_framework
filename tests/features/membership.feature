Feature: Membership Management

  Scenario: Verify Successful Membership Creation
    Given the admin is logged in and ready to manage memberships
    When the admin navigates to the Memberships page
    And the admin adds a new membership
    Then the membership creation success message "Successfully Saved" should be displayed
    And the membership should be displayed

  Scenario: Verify Membership Deletion Cancellation
    Given the admin is logged in and ready to manage memberships
    When the admin navigates to the Memberships page
    And the admin selects the membership and cancels deletion
    Then the membership should still be displayed

  Scenario: Verify Delete Confirmation Dialog Close
    Given the admin is logged in and ready to manage memberships
    When the admin navigates to the Memberships page
    And the admin selects the membership and closes the delete dialog
    Then the membership should still be displayed

  Scenario: Verify Successful Membership Deletion
    Given the admin is logged in and ready to manage memberships
    When the admin navigates to the Memberships page
    And the admin confirms membership deletion
    Then the membership deletion success message "Successfully Deleted" should be displayed
    And the membership should be removed
