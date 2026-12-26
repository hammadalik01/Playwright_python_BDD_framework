
Feature: Admin Job Title Management

  Scenario: Verify Successful Job Title Creation
    Given the admin is logged in and ready to manage job titles
    When the admin navigates to the Job Titles page
    And the admin adds a new job title
    Then the Job Titles page should be displayed
