
import pytest
import allure

from pytest_bdd import scenarios, given, when, then, parsers

from pages.adminPage import AdminPage
from utilities.csv_reader import get_job_title_data
from utilities.logger import logger


scenarios("../features/admin.feature")


@pytest.fixture
def job_title_data():
    return get_job_title_data()


@given("the admin is logged in and ready to manage job titles")
def admin_logged_in(logged_in_page):

    logger.info("========== Admin Test Started ==========")

    return logged_in_page


@when("the admin navigates to the Job Titles page")
def navigate_to_job_titles(logged_in_page):

    admin = AdminPage(logged_in_page)

    with allure.step("Navigate to Admin"):
        logger.info("Navigating to Admin")

        admin.navigate_to_admin()

        logger.info("Successfully navigated to Admin")

    with allure.step("Navigate to Job Titles"):
        logger.info("Navigating to Job Titles")

        admin.navigate_to_job_titles()
        admin.verify_job_titles_page()

        logger.info("Job Titles page verified successfully")


@when("the admin adds a new job title")
def add_job_title(logged_in_page, job_title_data):

    admin = AdminPage(logged_in_page)

    for job_title, description, note in job_title_data:

        with allure.step(f"Add new Job Title: {job_title}"):

            logger.info(f"Adding new Job Title: {job_title}")

            admin.click_add_button()

            admin.add_job_title(
                job_title,
                description,
                note
            )

            logger.info(f"Job Title submitted: {job_title}")


@then("the Job Titles page should be displayed")
def verify_job_title_creation(logged_in_page):

    admin = AdminPage(logged_in_page)

    with allure.step("Verify Job Title creation"):

        logger.info("Verifying Job Titles page")

        admin.verify_job_titles_page()

        logger.info("Job Titles page verified successfully")

    logger.info("========== Admin Test Passed ==========")
