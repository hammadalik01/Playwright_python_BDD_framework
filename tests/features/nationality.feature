Feature: Nationality Management

  Scenario: Verify Total Nationality Record Count
    Given the admin is logged in and ready to manage nationalities
    When the admin navigates to the Nationalities page
    And the admin gets the total nationality record count
    And the admin counts records across all pages
    Then the total nationality records should match the counted records