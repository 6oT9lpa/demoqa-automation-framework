from datetime import date, datetime

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from framework.elements import ElementFactory
from framework.core.log_messages import InfoMessages
from framework.core.logger import get_logger
from framework.pages.base_page import BasePage
from framework.utils.locator import xpath_literal
from framework.utils.waiter import Waiter

logger = get_logger(__name__)


class DatePickerPage(BasePage):
    select_date_input = ElementFactory.input((By.ID, "datePickerMonthYearInput"), "Select Date input")
    date_and_time_input = ElementFactory.input((By.ID, "dateAndTimePickerInput"), "Date And Time input")
    month_select_locator = (By.CSS_SELECTOR, ".react-datepicker__month-select")
    year_select_locator = (By.CSS_SELECTOR, ".react-datepicker__year-select")

    @property
    def unique_element(self):
        return self.select_date_input

    def select_date_value(self) -> str:
        return self.select_date_input.get_attribute("value")

    def date_and_time_value(self) -> str:
        return self.date_and_time_input.get_attribute("value")

    def parsed_date_and_time_value(self) -> datetime:
        return datetime.strptime(self.date_and_time_value(), "%B %d, %Y %I:%M %p")

    def set_select_date(self, target_date: date) -> None:
        logger.info(InfoMessages.DATE_PICKER_SET_DATE.format(target_date=target_date))
        self.select_date_input.click()
        logger.info(InfoMessages.DATE_PICKER_SELECT_MONTH.format(month=target_date.month - 1))
        Select(Waiter.visible(self.month_select_locator)).select_by_value(str(target_date.month - 1))
        logger.info(InfoMessages.DATE_PICKER_SELECT_YEAR.format(year=target_date.year))
        Select(Waiter.visible(self.year_select_locator)).select_by_value(str(target_date.year))
        self._day_element(target_date).click()

    @staticmethod
    def expected_select_date_value(target_date: date) -> str:
        return target_date.strftime("%m/%d/%Y")

    def _day_element(self, target_date: date):
        day_locator = (
            By.XPATH,
            "//div[contains(@class, 'react-datepicker__day') "
            "and not(contains(@class, 'react-datepicker__day--outside-month')) "
            f"and normalize-space()={xpath_literal(str(target_date.day))}]",
        )
        return Waiter.clickable(day_locator)
