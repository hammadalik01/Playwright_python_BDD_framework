import allure
from pytest_bdd import scenarios, given, when, then, parsers
from pages.pimPage import PimPage
from testData.test_data import TestData
from utilities.logger import logger


scenarios("../features/pim.feature")


@given("the user is logged in and on the Dashboard")
def user_on_dashboard(logged_in_page):

    logger.info("========== PIM Test Started ==========")

    return logged_in_page


@when("the user navigates to PIM")
def navigate_to_pim(logged_in_page):

    pim = PimPage(logged_in_page)

    with allure.step("Navigate to PIM"):
        logger.info("Navigating to PIM")

        pim.navigate_to_pim()

        logger.info("Successfully navigated to PIM")


@when("the user opens the Add Employee form")
def open_add_employee_form(logged_in_page):

    pim = PimPage(logged_in_page)

    with allure.step("Click Add Employee"):
        logger.info("Clicking Add Employee")

        pim.click_on_add_employee()

        logger.info("Add Employee form opened")


@when("the user enters valid employee details")
def enter_employee_details(logged_in_page):

    pim = PimPage(logged_in_page)

    with allure.step("Enter employee details"):
        logger.info("Entering employee details")

        pim.add_employee(
            TestData.FIRST_NAME,
            TestData.Middle_NAME,
            TestData.LAST_NAME
        )

        logger.info("Employee details submitted successfully")


@then("the Personal Details page should be displayed")
def verify_personal_details_page(logged_in_page):

    pim = PimPage(logged_in_page)

    with allure.step("Verify Personal Details page"):
        logger.info("Verifying Personal Details page")

        pim.verify_personal_details_page()

        logger.info("Personal Details page verified successfully")

    logger.info("========== PIM Test Passed ==========")