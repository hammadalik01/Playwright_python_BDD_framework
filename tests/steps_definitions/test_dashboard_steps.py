import allure
from pytest_bdd import scenarios, given, when, then
from pages.dashboardPage import DashboardPage
from utilities.logger import logger


scenarios("../features/dashboard.feature")


@given("the user is logged in and on the Dashboard")
def user_on_dashboard(logged_in_page):

    logger.info("========== Dashboard Test Started ==========")

    return logged_in_page


@when("the user navigates to PIM")
def navigate_to_pim(logged_in_page):

    dashboard = DashboardPage(logged_in_page)

    with allure.step("Navigate to PIM"):
        logger.info("Navigating from Dashboard to PIM")

        dashboard.navigate_to_pim()

        logger.info("PIM navigation action completed")


@then("the PIM page should be displayed")
def verify_pim_navigation(logged_in_page):

    with allure.step("Verify PIM page navigation"):
        logger.info("Verifying PIM page URL")

        logged_in_page.wait_for_url(
            "**/web/index.php/pim/viewEmployeeList"
        )

        logger.info("PIM page navigation verified successfully")

    logger.info("========== Dashboard Test Passed ==========")