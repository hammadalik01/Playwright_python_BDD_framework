import allure
from pytest_bdd import scenarios, given, when, then
from pages.skillPage import SkillPage
from testData.test_data import TestData
from utilities.logger import logger

scenarios("../features/skill.feature")

# ==================== Given Steps ====================

@given("the admin is logged in and ready to manage skills")
def admin_logged_in(logged_in_page):

    logger.info("========== Skill Test Started ==========")

    return logged_in_page

# ==================== Navigation ====================

@when("the admin navigates to the Skills page")
def navigate_to_skills(logged_in_page):

    skill = SkillPage(logged_in_page)

    with allure.step("Navigate to Skills page"):

        logger.info("Navigating to Skills page")

        skill.navigate_to_skills_page()
        skill.verify_skills_page()

        logger.info("Skills page opened successfully")


# ==================== Create Skill ====================

@when("the admin adds a new skill")
def add_skill(logged_in_page):

    skill = SkillPage(logged_in_page)

    with allure.step("Create new skill"):

        logger.info("Creating new skill")

        skill.click_add_button()

        skill.add_skill(
            TestData.SKILL_NAME,
            TestData.SKILL_DESCRIPTION
        )


# ==================== Verify Skill Creation ====================

@then("the skill creation success message should be displayed")
def verify_skill_creation(logged_in_page):

    skill = SkillPage(logged_in_page)

    with allure.step("Verify skill creation success message"):

        skill.verify_success_message(TestData.SUCCESS_MESSAGE)

        logger.info("Skill created successfully")

    logger.info("========== Skill Test Passed ==========")