Feature: Login Functionality

  @login
  Scenario: Verify Successful Login
    Given the user opens the application login page
    When the user enters valid credentials
    Then the user should be redirected to the dashboard