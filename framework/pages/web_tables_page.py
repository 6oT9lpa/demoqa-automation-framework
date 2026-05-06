from selenium.webdriver.common.by import By

from framework.core.logger import get_logger
from framework.models import UserData
from framework.elements import ElementFactory
from framework.forms import RegistrationForm
from framework.pages.base_page import BasePage
from framework.utils.web_table import WebTableUtils

logger = get_logger(__name__)


class WebTablesPage(BasePage):
    _ADD_BUTTON_LOCATOR = (By.ID, "addNewRecordButton")
    _TABLE_ROW_LOCATOR = (By.CSS_SELECTOR, "table tbody tr")
    _TABLE_CELL_LOCATOR = (By.CSS_SELECTOR, "td")
    _DELETE_BUTTON_LOCATOR = (By.XPATH, ".//*[starts-with(@id, 'delete-record-')]")

    header = ElementFactory.text((By.XPATH, "//div[contains(@class, 'main-header') and normalize-space()='Web Tables']"), "Web tables page header")
    add_button = ElementFactory.button(_ADD_BUTTON_LOCATOR, "Add new record button")

    def __init__(self) -> None:
        super().__init__(self._ADD_BUTTON_LOCATOR, "Web tables page")

    def open_registration_form(self) -> RegistrationForm:
        self.add_button.click()
        return RegistrationForm()

    def add_user(self, user: UserData) -> None:
        logger.info("Adding user through web table form: user='%s'", self._user_log_value(user))
        registration_form = self.open_registration_form()
        registration_form.fill(user)
        registration_form.submit()

    def records(self) -> list[UserData]:
        records = WebTableUtils.records(
            self._TABLE_ROW_LOCATOR,
            self._TABLE_CELL_LOCATOR,
            self._record_from_cells,
        )

        logger.info(
            "Web table records received: count=%s, records=%s",
            len(records),
            [self._user_log_value(record) for record in records],
        )
        return records

    def delete_user(self, user: UserData) -> None:
        logger.info("Deleting user from web table: user='%s'", self._user_log_value(user))
        deleted = WebTableUtils.click_row_button(
            self._TABLE_ROW_LOCATOR,
            self._TABLE_CELL_LOCATOR,
            self._DELETE_BUTTON_LOCATOR,
            user,
            self._record_from_cells,
        )
        if not deleted:
            raise AssertionError(f"Web table user was not found: {self._user_log_value(user)}")

    @staticmethod
    def _record_from_cells(cells: list[str]) -> UserData | None:
        if len(cells) < 6 or not any(cells[:6]):
            return None

        return UserData(
            first_name=cells[0],
            last_name=cells[1],
            age=cells[2],
            email=cells[3],
            salary=cells[4],
            department=cells[5],
        )

    @staticmethod
    def _user_log_value(user: UserData) -> str:
        return user.email
