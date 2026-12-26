import allure
from pytest_bdd import scenarios, given, when, then, parsers
from pages.licensesPage import LicensesPage
from testData.test_data import TestData
from utilities.logger import logger


scenarios("../features/licenses.feature")


# ==================== Given Steps ====================

@given("the admin is logged in and ready to manage licenses")
def admin_logged_in(logged_in_page):

    logger.info("========== License Test Started ==========")

    return logged_in_page


# ==================== Navigation ====================

@when("the admin navigates to the Licenses page")
def navigate_to_licenses(logged_in_page):

    license_page = LicensesPage(logged_in_page)

    with allure.step("Navigate to Licenses page"):

        logger.info("Navigating to Licenses page")

        license_page.navigate_to_licenses_page()

        logger.info("Licenses page opened successfully")


# ==================== License Creation ====================

@when("the admin adds a new license")
def add_license(logged_in_page):

    license_page = LicensesPage(logged_in_page)

    with allure.step("Add new License"):

        logger.info(f"Adding license: {TestData.LICENSE_NAME}")

        license_page.click_add_button()

        license_page.add_license(
            TestData.LICENSE_NAME
        )


@then(parsers.parse(
    'the license creation success message "{success_message}" should be displayed'
))
def verify_license_creation(logged_in_page, success_message):

    license_page = LicensesPage(logged_in_page)

    with allure.step("Verify License creation"):

        assert success_message == TestData.SUCCESS_MESSAGE

        license_page.verify_success_message(TestData.SUCCESS_MESSAGE)

        logger.info("License created successfully")


# ==================== License Update ====================

@when("the admin updates the existing license")
def edit_license(logged_in_page):

    license_page = LicensesPage(logged_in_page)

    with allure.step("Edit existing License"):

        logger.info(
            f"Updating license from {TestData.LICENSE_NAME} "
            f"to {TestData.EDIT_LICENSE_NAME}"
        )

        license_page.edit_license(
            TestData.LICENSE_NAME,
            TestData.EDIT_LICENSE_NAME
        )


@then("the updated license should be displayed")
def verify_license_update(logged_in_page):

    license_page = LicensesPage(logged_in_page)

    with allure.step("Verify License update"):

        license_page.verify_license_exists(
            TestData.EDIT_LICENSE_NAME
        )

        logger.info("License updated successfully")


# ==================== License Deletion ====================

@when("the admin deletes the existing license")
def delete_license(logged_in_page):

    license_page = LicensesPage(logged_in_page)

    with allure.step("Delete existing License"):

        logger.info(f"Deleting license: {TestData.EDIT_LICENSE_NAME}")

        license_page.delete_license(
            TestData.EDIT_LICENSE_NAME
        )


@then(parsers.parse(
    'the license deletion success message "{success_message}" should be displayed'
))
def verify_license_deletion(logged_in_page, success_message):

    license_page = LicensesPage(logged_in_page)

    with allure.step("Verify License deletion"):

        assert success_message == TestData.SUCCESS_DELETE_MESSAGE

        license_page.verify_success_message(TestData.SUCCESS_DELETE_MESSAGE)

        logger.info("License deleted successfully")

    logger.info("========== License Test Passed ==========")
