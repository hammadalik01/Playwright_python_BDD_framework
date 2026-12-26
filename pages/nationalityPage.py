
from playwright.sync_api import expect

from pages.basePage import BasePage


class NationalityPage(BasePage):

    # ==================== Locators ====================

    admin_menu = "//span[normalize-space()='Admin']"
    nationalities_option = "//a[normalize-space()='Nationalities']"

    total_records_text = "//span[@class='oxd-text oxd-text--span']"

    pagination_buttons = "//nav[@aria-label='Pagination Navigation']//button"

    nationality_rows = "//div[@class='oxd-table-body']//div[@role='row']"


    # ==================== Navigation ====================

    def navigate_to_nationalities_page(self):
        self.click_element(self.admin_menu)
        self.click_element(self.nationalities_option)


    # ==================== Record Count ====================

    def get_total_records(self):

        records_text = self.page.locator(
            self.total_records_text
        ).inner_text()

        total_records = int(
            records_text.split("(")[1].split(")")[0]
        )

        return total_records

    def count_records_across_pages(self):

        counted_records = 0

        rows = self.page.locator(self.nationality_rows)

        next_button = self.page.locator(
            "//nav[@aria-label='Pagination Navigation']//button"
            "[contains(@class,'oxd-pagination-page-item--previous-next')]"
            "[.//i[contains(@class,'bi-chevron-right')]]"
        )

        page_buttons = self.page.locator(
            "//nav[@aria-label='Pagination Navigation']//button"
            "[contains(@class,'oxd-pagination-page-item--page')]"
        )

        while True:

            # Count records on the current page
            expect(rows.first).to_be_visible()

            current_page_rows = rows.count()
            counted_records += current_page_rows

            # If Next arrow exists, click it
            if next_button.count() > 0:

                next_button.click()

            else:

                # Next arrow has changed into the final page number
                last_page_button = page_buttons.last

                if "page-selected" in last_page_button.get_attribute("class"):
                    break

                last_page_button.click()

        return counted_records