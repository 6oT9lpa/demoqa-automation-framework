from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement

from framework.core.browser import Browser
from framework.core.logger import get_logger
from framework.models import UserData
from framework.elements import ElementFactory
from framework.forms import RegistrationForm
from framework.pages.base_page import BasePage
from framework.utils.text_utils import TextUtils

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
        records: list[UserData] = []
        for row in self._rows():
            record = self._row_record(row)
            if record is not None:
                records.append(record)

        logger.info(
            "Web table records received: count=%s, records=%s",
            len(records),
            [self._user_log_value(record) for record in records],
        )
        return records

    def delete_user(self, user: UserData) -> None:
        logger.info("Deleting user from web table: user='%s'", self._user_log_value(user))
        row = self._find_user_row(user)
        if row is None:
            raise AssertionError(f"Web table user was not found: {self._user_log_value(user)}")
        row.find_element(*self._DELETE_BUTTON_LOCATOR).click()

    def _find_user_row(self, user: UserData) -> WebElement | None:
        for row in self._rows():
            if self._row_record(row) == user:
                return row
        return None

    def _rows(self) -> list[WebElement]:
        return [
            row
            for row in Browser().get_driver().find_elements(*self._TABLE_ROW_LOCATOR)
            if row.is_displayed()
        ]

    def _row_record(self, row: WebElement) -> UserData | None:
        cells = [
            TextUtils.normalize(cell.text)
            for cell in row.find_elements(*self._TABLE_CELL_LOCATOR)
        ]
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
