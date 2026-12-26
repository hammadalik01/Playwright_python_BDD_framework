Feature: Modules Configuration

  Scenario: Verify Successful Leave Module Disable
    Given the admin is logged in and ready to manage modules
    When the admin navigates to Modules Configuration
    And the admin disables the Leave Module
    Then the Leave Module should be disabled

  Scenario: Verify Successful Leave Module Enable
    Given the admin is logged in and ready to manage modules
    When the admin navigates to Modules Configuration
    And the admin enables the Leave Module
    Then the Leave Module should be enabled