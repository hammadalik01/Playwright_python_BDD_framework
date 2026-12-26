
Feature: Education Management

  Scenario Outline: Verify Successful Education Creation
    Given the admin is logged in and ready to manage education
    When the admin navigates to the Education page
    And the admin adds a new education "<education_name>"
    Then the education creation success message "<success_message>" should be displayed

    Examples:
      | education_name             | success_message    |
      | Human Computer Interaction | Successfully Saved |

  Scenario: Verify Successful Education Update
    Given the admin is logged in and ready to manage education
    When the admin navigates to the Education page
    And the admin updates the education "Human Computer Interaction" to "Digital Learning Game"
    Then the education should be updated to "Digital Learning Game"

  Scenario Outline: Verify Successful Education Deletion
    Given the admin is logged in and ready to manage education
    When the admin navigates to the Education page
    And the admin deletes the education "<education_name>"
    Then the education deletion success message "<success_message>" should be displayed

    Examples:
      | education_name        | success_message      |
      | Digital Learning Game | Successfully Deleted |
