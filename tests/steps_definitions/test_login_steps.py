import allure
from pytest_bdd import scenarios, given, when, then, parsers

from pages.loginPage import LoginPage
from utilities.config_reader import ConfigReader
from utilities.logger import logger


scenarios("../features/login.feature")


@given("the user opens the application login page")
def open_login_page(page):

    logger.info("========== Login Test Started ==========")

    with allure.step("Open login page"):
        logger.info("Opening application login page")

        page.goto(ConfigReader.QA_URL)

        logger.info("Login page opened successfully")


@when("the user enters valid credentials")
def enter_valid_credentials(page):

    with allure.step("Enter valid credentials"):
        logger.info("Starting login process")

        login = LoginPage(page)

        login.login(
            ConfigReader.USERNAME,
            ConfigReader.PASSWORD
        )

        logger.info("Login actions completed")


@then("the user should be redirected to the dashboard")
def verify_dashboard_navigation(page):

    with allure.step("Verify dashboard navigation"):
        logger.info("Verifying dashboard navigation")

        page.wait_for_url("**/dashboard/index")

        assert "dashboard" in page.url.lower()

        logger.info("Dashboard navigation verified successfully")

    logger.info("========== Login Test Passed ==========")