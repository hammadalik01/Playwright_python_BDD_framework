Feature: PIM Employee Management

  Scenario: Verify Successful Employee Creation
    Given the user is logged in and on the Dashboard
    When the user navigates to PIM
    And the user opens the Add Employee form
    And the user enters valid employee details
    Then the Personal Details page should be displayed