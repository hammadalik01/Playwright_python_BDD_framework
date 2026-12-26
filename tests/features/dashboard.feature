Feature: Dashboard Navigation

  Scenario: Verify Navigation to PIM
    Given the user is logged in and on the Dashboard
    When the user navigates to PIM
    Then the PIM page should be displayed