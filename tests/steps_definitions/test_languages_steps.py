import allure
from pytest_bdd import scenarios, given, when, then, parsers
from pages.languagesPage import LanguagesPage
from testData.test_data import TestData
from utilities.logger import logger


scenarios("../features/languages.feature")


# ==================== Given Steps ====================

@given("the admin is logged in and ready to manage languages")
def admin_logged_in(logged_in_page):

    logger.info("========== Language Test Started ==========")

    return logged_in_page


# ==================== Navigation ====================

@when("the admin navigates to the Languages page")
def navigate_to_languages(logged_in_page):

    language = LanguagesPage(logged_in_page)

    with allure.step("Navigate to Languages page"):

        logger.info("Navigating to Languages page")

        language.navigate_to_languages_page()
        language.verify_languages_page()

        logger.info("Languages page opened successfully")


# ==================== Required Field Validation ====================

@when("the admin submits an empty language form")
def submit_empty_language_form(logged_in_page):

    language = LanguagesPage(logged_in_page)

    with allure.step("Submit empty language form"):

        language.click_add_button()
        language.click_save_button()


@then("the required language field validation should be displayed")
def verify_required_language_validation(logged_in_page):

    language = LanguagesPage(logged_in_page)

    with allure.step("Verify required language field validation"):

        language.verify_required_field_validation()

        logger.info("Required field validation successful")


# ==================== Cancel Button ====================

@when("the admin clicks Add and Cancel")
def click_add_and_cancel(logged_in_page):

    language = LanguagesPage(logged_in_page)

    with allure.step("Click Add and Cancel"):

        language.click_add_button()
        language.click_cancel_button()


@then("the language form should be closed")
def verify_language_form_closed(logged_in_page):

    language = LanguagesPage(logged_in_page)

    with allure.step("Verify language form is closed"):

        language.verify_language_form_closed()

        logger.info("Language form closed successfully")


# ==================== Duplicate Language Validation ====================

@when("the admin attempts to add a duplicate language")
def add_duplicate_language(logged_in_page):

    language = LanguagesPage(logged_in_page)

    with allure.step("Attempt to add duplicate language"):

        language.click_add_button()

        language.add_language(
            TestData.DUPLICATE_LANGUAGE_NAME
        )


@then("the duplicate language validation should be displayed")
def verify_duplicate_language(logged_in_page):

    language = LanguagesPage(logged_in_page)

    with allure.step("Verify duplicate language validation"):

        language.verify_duplicate_language_validation()

        logger.info("Duplicate language validation successful")


# ==================== Language Creation ====================

@when("the admin adds a new language")
def add_language(logged_in_page):

    language = LanguagesPage(logged_in_page)

    with allure.step("Add new language"):

        logger.info(f"Adding language: {TestData.LANGUAGE_NAME}")

        language.click_add_button()
        language.add_language(TestData.LANGUAGE_NAME)


@then(parsers.parse(
    'the language creation success message "{success_message}" should be displayed'
))
def verify_language_creation(logged_in_page, success_message):

    language = LanguagesPage(logged_in_page)

    with allure.step("Verify language creation"):

        assert success_message == TestData.SUCCESS_MESSAGE

        language.verify_success_message(TestData.SUCCESS_MESSAGE)

        logger.info("Language created successfully")


# ==================== Language Deletion ====================

@when("the admin deletes the language")
def delete_language(logged_in_page):

    language = LanguagesPage(logged_in_page)

    with allure.step(f"Delete language: {TestData.LANGUAGE_NAME}"):

        logger.info(f"Deleting language: {TestData.LANGUAGE_NAME}")

        language.delete_language(TestData.LANGUAGE_NAME)


@then(parsers.parse(
    'the language deletion success message "{success_message}" should be displayed'
))
def verify_language_deletion(logged_in_page, success_message):

    language = LanguagesPage(logged_in_page)

    with allure.step("Verify language deletion"):

        assert success_message == TestData.SUCCESS_DELETE_MESSAGE

        language.verify_success_message(TestData.SUCCESS_DELETE_MESSAGE)

        logger.info("Language deleted successfully")

    logger.info("========== Language Test Passed ==========")