
from pages.basePage import BasePage
from testData.test_data import TestData


class EducationPage(BasePage):

    # Locators
    admin_menu = "//span[normalize-space()='Admin']"
    qualifications_menu = "//span[normalize-space()='Qualifications']"
    education_option = "//a[normalize-space()='Education']"
    education_header = "//h6[normalize-space()='Education']"

    add_button = ".oxd-icon.bi-plus.oxd-button-icon"
    education_name_input = "form.oxd-form input.oxd-input"
    save_button = "//button[@type='submit']"
    success_toast = ".oxd-toast--success"

    # Edit Education Locators
    edit_education_name_input = "form.oxd-form input.oxd-input"

    # Locators for Delete
    confirm_delete_button = "//button[normalize-space()='Yes, Delete']"

    # Actions
    def navigate_to_admin(self):
        self.click_element(self.admin_menu)

    def navigate_to_education(self):
        self.click_element(self.qualifications_menu)
        self.click_element(self.education_option)

    def navigate_to_education_page(self):
        self.navigate_to_admin()
        self.navigate_to_education()

    def click_add_button(self):
        self.click_element(self.add_button)

    def enter_education_name(self, education_name):
        self.enter_text(self.education_name_input, education_name)

    def click_save_button(self):
        self.click_element(self.save_button)

    def add_education(self, education_name):
        self.enter_education_name(education_name)
        self.click_save_button()

    # Assertions
    def verify_education_page(self):
        self.verify_element_visible(self.education_header)

    def verify_success_message(self, message):
        self.verify_element_visible(self.success_toast)
        self.verify_element_contains_text(self.success_toast, message)

    def verify_education_exists(self, education_name):

        education_row = self.page.get_by_role("row").filter(
            has_text=education_name
        )

        education_row.wait_for(state="visible")

    # Actions For Education Update
    def click_edit_button(self, education_name):

        row = self.page.get_by_role("row").filter(
            has_text=education_name
        )

        row.wait_for(state="visible")

        edit_button = row.locator(
            "button:has(i.bi-pencil-fill)"
        )

        edit_button.wait_for(state="visible")
        edit_button.click()

    def edit_education_name(self, education_name):

        name_input = self.page.locator(
            self.edit_education_name_input
        )

        name_input.wait_for(state="visible")
        name_input.fill(education_name)

    def edit_education(self, existing_name, new_name):

        self.click_edit_button(existing_name)

        self.edit_education_name(new_name)

        edit_form = self.page.locator("form.oxd-form")

        edit_save_button = edit_form.get_by_role(
            "button",
            name="Save"
        )

        edit_save_button.wait_for(state="visible")
        edit_save_button.click()

        self.verify_success_message(TestData.SUCCESS_UPDATE_MESSAGE)

        self.page.get_by_role("row").filter(
            has_text=new_name
        ).wait_for(state="visible")

        self.page.get_by_role("row").filter(
            has_text=existing_name
        ).wait_for(state="hidden")

    # Actions For Delete
    def click_delete_button(self, education_name):

        row = self.page.get_by_role("row").filter(
            has_text=education_name
        )

        row.wait_for(state="visible")

        delete_button = row.locator(
            "button:has(i.bi-trash)"
        )

        delete_button.click()

    def confirm_delete_education(self):
        self.click_element(self.confirm_delete_button)

    def delete_education(self, education_name):

        self.click_delete_button(education_name)

        self.confirm_delete_education()
