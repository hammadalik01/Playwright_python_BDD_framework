import allure
from pytest_bdd import scenarios, given, when, then, parsers
from pages.educationPage import EducationPage
from testData.test_data import TestData
from utilities.logger import logger


scenarios("../features/education.feature")


# ==================== Given Steps ====================

@given("the admin is logged in and ready to manage education")
def admin_logged_in(logged_in_page):

    logger.info("========== Education Test Started ==========")

    return logged_in_page


# ==================== Navigation ====================

@when("the admin navigates to the Education page")
def navigate_to_education(logged_in_page):

    education = EducationPage(logged_in_page)

    with allure.step("Navigate to Education page"):

        logger.info("Navigating to Education page")

        education.navigate_to_education_page()
        education.verify_education_page()

        logger.info("Education page opened successfully")


# ==================== Education Creation ====================

@when(parsers.parse('the admin adds a new education "{education_name}"'))
def add_education(logged_in_page, education_name):

    education = EducationPage(logged_in_page)

    with allure.step("Add new Education"):

        logger.info(f"Adding new education: {education_name}")

        education.click_add_button()
        education.add_education(education_name)

        logger.info(f"Education created: {education_name}")


@then(parsers.parse(
    'the education creation success message "{success_message}" should be displayed'
))
def verify_education_creation(logged_in_page, success_message):

    education = EducationPage(logged_in_page)

    with allure.step("Verify Education creation"):

        logger.info("Verifying Education creation")

        assert success_message == TestData.SUCCESS_MESSAGE

        education.verify_success_message(TestData.SUCCESS_MESSAGE)

        logger.info("Education created successfully")


# ==================== Education Update ====================

@when(parsers.parse(
    'the admin updates the education "{existing_name}" to "{updated_name}"'
))
def edit_education(logged_in_page, existing_name, updated_name):

    education = EducationPage(logged_in_page)

    with allure.step("Edit existing Education"):

        logger.info(
            f"Updating education from {existing_name} to {updated_name}"
        )

        education.edit_education(existing_name, updated_name)

        logger.info(
            f"Education updated from {existing_name} to {updated_name}"
        )


@then(parsers.parse(
    'the education should be updated to "{updated_name}"'
))
def verify_education_update(logged_in_page, updated_name):

    education = EducationPage(logged_in_page)

    with allure.step("Verify Education update"):

        logger.info("Verifying updated Education record")

        education.verify_education_exists(updated_name)

        logger.info("Education update verified successfully")


# ==================== Education Deletion ====================

@when(parsers.parse('the admin deletes the education "{education_name}"'))
def delete_education(logged_in_page, education_name):

    education = EducationPage(logged_in_page)

    with allure.step(f"Delete education: {education_name}"):

        logger.info(f"Deleting education: {education_name}")

        education.delete_education(education_name)

        logger.info(f"Education deleted: {education_name}")


@then(parsers.parse(
    'the education deletion success message "{success_message}" should be displayed'
))
def verify_education_deletion(logged_in_page, success_message):

    education = EducationPage(logged_in_page)

    with allure.step("Verify Education deletion"):

        logger.info("Verifying Education deletion")

        assert success_message == TestData.SUCCESS_DELETE_MESSAGE

        education.verify_success_message(TestData.SUCCESS_DELETE_MESSAGE)

        logger.info("Education deletion verified successfully")

    logger.info("========== Education Test Passed ==========")
