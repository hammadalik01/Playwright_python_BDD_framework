import allure
from pytest_bdd import scenarios, given, when, then
from pages.modulesPage import ModulesPage
from utilities.logger import logger


scenarios("../features/modules.feature")


# ==================== Given Steps ====================

@given("the admin is logged in and ready to manage modules")
def admin_logged_in(logged_in_page):

    logger.info("========== Modules Test Started ==========")

    return logged_in_page


# ==================== Navigation ====================

@when("the admin navigates to Modules Configuration")
def navigate_to_modules(logged_in_page):

    modules_page = ModulesPage(logged_in_page)

    with allure.step("Navigate to Modules Configuration"):

        logger.info("Navigating to Modules Configuration")

        modules_page.navigate_to_modules_page()

        logger.info("Modules Configuration page opened successfully")


# ==================== Leave Module Disable ====================

@when("the admin disables the Leave Module")
def disable_leave_module(logged_in_page):

    modules_page = ModulesPage(logged_in_page)

    with allure.step("Disable Leave Module"):

        logger.info("Disabling Leave Module")

        modules_page.disable_leave_module()


@then("the Leave Module should be disabled")
def verify_leave_module_disabled(logged_in_page):

    modules_page = ModulesPage(logged_in_page)

    with allure.step("Verify Leave Module is disabled"):

        leave_checkbox = logged_in_page.locator(
            modules_page.leave_module
        )

        assert not leave_checkbox.is_checked()

        logger.info("Leave Module disabled successfully")


# ==================== Leave Module Enable ====================

@when("the admin enables the Leave Module")
def enable_leave_module(logged_in_page):

    modules_page = ModulesPage(logged_in_page)

    with allure.step("Enable Leave Module"):

        logger.info("Enabling Leave Module")

        modules_page.enable_leave_module()


@then("the Leave Module should be enabled")
def verify_leave_module_enabled(logged_in_page):

    modules_page = ModulesPage(logged_in_page)

    with allure.step("Verify Leave Module is enabled"):

        leave_checkbox = logged_in_page.locator(
            modules_page.leave_module
        )

        assert leave_checkbox.is_checked()

        logger.info("Leave Module enabled successfully")

    logger.info("========== Modules Test Passed ==========")