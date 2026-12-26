Feature: Skill Management

  Scenario: Verify Successful Skill Creation
    Given the admin is logged in and ready to manage skills
    When the admin navigates to the Skills page
    And the admin adds a new skill
    Then the skill creation success message should be displayed