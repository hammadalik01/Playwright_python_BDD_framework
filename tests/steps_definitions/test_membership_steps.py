import allure
from pytest_bdd import scenarios, given, when, then, parsers
from pages.membershipPage import MembershipPage
from testData.test_data import TestData
from utilities.logger import logger


scenarios("../features/membership.feature")


# ==================== Given Steps ====================

@given("the admin is logged in and ready to manage memberships")
def admin_logged_in(logged_in_page):

    logger.info("========== Membership Test Started ==========")

    return logged_in_page


# ==================== Navigation ====================

@when("the admin navigates to the Memberships page")
def navigate_to_memberships(logged_in_page):

    membership = MembershipPage(logged_in_page)

    with allure.step("Navigate to Memberships page"):

        logger.info("Navigating to Memberships page")

        membership.navigate_to_memberships_page()
        membership.verify_memberships_page()

        logger.info("Memberships page opened successfully")


# ==================== Membership Creation ====================

@when("the admin adds a new membership")
def add_membership(logged_in_page):

    membership = MembershipPage(logged_in_page)

    with allure.step("Add new Membership"):

        logger.info(f"Adding membership: {TestData.MEMBERSHIP_NAME}")

        membership.click_add_button()
        membership.add_membership(TestData.MEMBERSHIP_NAME)


@then(parsers.parse(
    'the membership creation success message "{success_message}" should be displayed'
))
def verify_membership_creation(logged_in_page, success_message):

    membership = MembershipPage(logged_in_page)

    with allure.step("Verify Membership creation"):

        assert success_message == TestData.SUCCESS_MESSAGE

        membership.verify_success_message(TestData.SUCCESS_MESSAGE)

        logger.info("Membership created successfully")


@then("the membership should be displayed")
def verify_membership_exists(logged_in_page):

    membership = MembershipPage(logged_in_page)

    with allure.step("Verify Membership exists"):

        membership.verify_membership_exists(TestData.MEMBERSHIP_NAME)

        logger.info("Membership exists successfully")


# ==================== Membership Deletion Cancellation ====================

@when("the admin selects the membership and cancels deletion")
def cancel_membership_deletion(logged_in_page):

    membership = MembershipPage(logged_in_page)

    with allure.step("Select membership and cancel deletion"):

        logger.info("Cancelling membership deletion")

        membership.select_membership(TestData.MEMBERSHIP_NAME)
        membership.click_delete_selected_button()
        membership.cancel_membership_deletion()


@then("the membership should still be displayed")
def verify_membership_still_exists(logged_in_page):

    membership = MembershipPage(logged_in_page)

    with allure.step("Verify Membership still exists"):

        membership.verify_membership_exists(TestData.MEMBERSHIP_NAME)

        logger.info("Membership still exists successfully")


# ==================== Delete Confirmation Dialog Close ====================

@when("the admin selects the membership and closes the delete dialog")
def close_membership_delete_dialog(logged_in_page):

    membership = MembershipPage(logged_in_page)

    with allure.step("Close membership delete confirmation dialog"):

        logger.info("Closing membership delete confirmation dialog")

        membership.select_membership(TestData.MEMBERSHIP_NAME)
        membership.click_delete_selected_button()

        membership.verify_delete_confirmation_visible()
        membership.close_delete_dialog()


# ==================== Successful Membership Deletion ====================

@when("the admin confirms membership deletion")
def delete_membership(logged_in_page):

    membership = MembershipPage(logged_in_page)

    with allure.step("Confirm Membership deletion"):

        logger.info(f"Deleting membership: {TestData.MEMBERSHIP_NAME}")

        membership.select_membership(TestData.MEMBERSHIP_NAME)
        membership.click_delete_selected_button()
        membership.confirm_membership_deletion()


@then(parsers.parse(
    'the membership deletion success message "{success_message}" should be displayed'
))
def verify_membership_deletion(logged_in_page, success_message):

    membership = MembershipPage(logged_in_page)

    with allure.step("Verify Membership deletion"):

        assert success_message == TestData.SUCCESS_DELETE_MESSAGE

        membership.verify_success_message(TestData.SUCCESS_DELETE_MESSAGE)

        logger.info("Membership deleted successfully")


@then("the membership should be removed")
def verify_membership_removed(logged_in_page):

    membership = MembershipPage(logged_in_page)

    with allure.step("Verify Membership is removed"):

        membership.verify_membership_removed(TestData.MEMBERSHIP_NAME)

        logger.info("Membership removal verified successfully")

    logger.info("========== Membership Test Passed ==========")