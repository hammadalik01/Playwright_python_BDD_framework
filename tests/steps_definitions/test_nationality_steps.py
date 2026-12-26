
import allure
from pytest_bdd import scenarios, given, when, then
from pages.nationalityPage import NationalityPage
from utilities.logger import logger


scenarios("../features/nationality.feature")


# ==================== Given Steps ====================

@given("the admin is logged in and ready to manage nationalities")
def admin_logged_in(logged_in_page):

    logger.info("========== Nationality Test Started ==========")

    return logged_in_page


# ==================== Navigation ====================

@when("the admin navigates to the Nationalities page")
def navigate_to_nationalities(logged_in_page):

    nationality_page = NationalityPage(logged_in_page)

    with allure.step("Navigate to Nationalities page"):

        logger.info("Navigating to Nationalities page")

        nationality_page.navigate_to_nationalities_page()

        logger.info("Nationalities page opened successfully")


# ==================== Get Total Record Count ====================

@when(
    "the admin gets the total nationality record count",
    target_fixture="get_total_nationality_records"
)
def get_total_nationality_records(logged_in_page):

    nationality_page = NationalityPage(logged_in_page)

    with allure.step("Get total record count"):

        logger.info("Getting total nationality record count")

        total_records = nationality_page.get_total_records()

        logger.info(f"Total nationality records: {total_records}")

        return total_records


# ==================== Count Records Across All Pages ====================

@when(
    "the admin counts records across all pages",
    target_fixture="count_nationality_records"
)
def count_nationality_records(logged_in_page):

    nationality_page = NationalityPage(logged_in_page)

    with allure.step("Count records across all pages"):

        logger.info("Counting nationality records across all pages")

        counted_records = nationality_page.count_records_across_pages()

        logger.info(f"Counted nationality records: {counted_records}")

        return counted_records


# ==================== Verify Total Record Count ====================

@then("the total nationality records should match the counted records")
def verify_nationality_record_count(
    get_total_nationality_records,
    count_nationality_records
):

    with allure.step("Verify total nationality records"):

        assert count_nationality_records == get_total_nationality_records, (
            f"Expected {get_total_nationality_records} records, "
            f"but counted {count_nationality_records} records."
        )

        logger.info("Nationality record count test passed")

    logger.info("========== Nationality Test Passed ==========")
