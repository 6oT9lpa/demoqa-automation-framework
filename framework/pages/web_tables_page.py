from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait

from framework.core.settings import ConfigManager
from framework.core.log_messages import InfoMessages
from framework.core.logger import get_logger
from framework.elements import ElementFactory
from framework.forms import RegistrationForm
from framework.pages.base_page import BasePage
from framework.utils.locator import xpath_literal

logger = get_logger(__name__)


class WebTablesPage(BasePage):
    header = ElementFactory.text(
        (By.XPATH, "//div[contains(@class, 'main-header') and normalize-space()='Web Tables']"),
        "Web tables page header",
    )
    add_button = ElementFactory.button((By.ID, "addNewRecordButton"), "Add new record button")

    @property
    def unique_element(self):
        return self.add_button

    def open_registration_form(self) -> RegistrationForm:
        self.add_button.click()
        return RegistrationForm()

    def add_user(self, user: dict[str, str]) -> None:
        logger.info(InfoMessages.TABLE_ADD_USER.format(user=self._user_log_value(user)))
        registration_form = self.open_registration_form()
        registration_form.fill(user)
        registration_form.submit()

    def records_count(self) -> int:
        rows = self.driver.find_elements(By.CSS_SELECTOR, "table tbody tr")
        count = sum(1 for row in rows if self._row_has_data(row))
        logger.info(InfoMessages.TABLE_RECORDS_COUNT.format(count=count))
        return count

    def is_user_present(self, user: dict[str, str]) -> bool:
        present = self._find_user_row(user, timeout=1) is not None
        logger.info(InfoMessages.TABLE_USER_PRESENT.format(user=self._user_log_value(user), present=present))
        return present

    def delete_user(self, user: dict[str, str]) -> None:
        logger.info(InfoMessages.TABLE_DELETE_USER.format(user=self._user_log_value(user)))
        row = self._find_user_row(user)
        delete_button = row.find_element(By.XPATH, ".//*[starts-with(@id, 'delete-record-')]")
        delete_button.click()

    def _find_user_row(self, user: dict[str, str], timeout: int | None = None) -> WebElement | None:
        locator = (
            By.XPATH,
            "//table//tbody/tr"
            f"[td[normalize-space()={xpath_literal(user['first_name'])}]]"
            f"[td[normalize-space()={xpath_literal(user['last_name'])}]]"
            f"[td[normalize-space()={xpath_literal(str(user['age']))}]]"
            f"[td[normalize-space()={xpath_literal(user['email'])}]]"
            f"[td[normalize-space()={xpath_literal(str(user['salary']))}]]"
            f"[td[normalize-space()={xpath_literal(user['department'])}]]",
        )

        try:
            return WebDriverWait(self.driver, self._resolve_timeout(timeout)).until(
                lambda driver: self._visible_element(driver.find_elements(*locator))
            )
        except TimeoutException:
            return None

    @staticmethod
    def _resolve_timeout(timeout: int | None) -> int:
        return timeout if timeout is not None else ConfigManager().config.explicit_wait

    @staticmethod
    def _visible_element(elements: list[WebElement]) -> WebElement | bool:
        for element in elements:
            if element.is_displayed():
                return element
        return False

    @staticmethod
    def _row_has_data(row: WebElement) -> bool:
        cells = row.find_elements(By.CSS_SELECTOR, "td")
        return any(cell.text.strip() for cell in cells)

    @staticmethod
    def _user_log_value(user: dict[str, str]) -> str:
        return str(user.get("email", user))
