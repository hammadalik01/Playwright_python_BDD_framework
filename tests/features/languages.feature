Feature: Language Management

  Scenario: Verify Required Language Field Validation
    Given the admin is logged in and ready to manage languages
    When the admin navigates to the Languages page
    And the admin submits an empty language form
    Then the required language field validation should be displayed

  Scenario: Verify Cancel Button Functionality
    Given the admin is logged in and ready to manage languages
    When the admin navigates to the Languages page
    And the admin clicks Add and Cancel
    Then the language form should be closed

  Scenario: Verify Duplicate Language Validation
    Given the admin is logged in and ready to manage languages
    When the admin navigates to the Languages page
    And the admin attempts to add a duplicate language
    Then the duplicate language validation should be displayed

  Scenario: Verify Successful Language Creation
    Given the admin is logged in and ready to manage languages
    When the admin navigates to the Languages page
    And the admin adds a new language
    Then the language creation success message "Successfully Saved" should be displayed

  Scenario: Verify Successful Language Deletion
    Given the admin is logged in and ready to manage languages
    When the admin navigates to the Languages page
    And the admin deletes the language
    Then the language deletion success message "Successfully Deleted" should be displayed