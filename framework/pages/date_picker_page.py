from datetime import date, datetime

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from framework.elements import ElementFactory
from framework.core.logger import get_logger
from framework.pages.base_page import BasePage
from framework.utils.date_utils import DateUtils
from framework.utils.locator_utils import LocatorUtils
from framework.utils.waiter import Waiter
from framework.constants.html import HtmlTag

logger = get_logger(__name__)


class DatePickerPage(BasePage):
    _SELECT_DATE_INPUT_LOCATOR = (By.ID, "datePickerMonthYearInput")

    select_date_input = ElementFactory.input(_SELECT_DATE_INPUT_LOCATOR, "Select Date input")
    date_and_time_input = ElementFactory.input((By.ID, "dateAndTimePickerInput"), "Date And Time input")
    month_select_locator = (By.CSS_SELECTOR, ".react-datepicker__month-select")
    year_select_locator = (By.CSS_SELECTOR, ".react-datepicker__year-select")

    def __init__(self) -> None:
        super().__init__(self._SELECT_DATE_INPUT_LOCATOR, "Date picker page")

    def select_date_value(self) -> str:
        return self.select_date_input.get_attribute(HtmlTag.VALUE)

    def date_and_time_value(self) -> str:
        return self.date_and_time_input.get_attribute(HtmlTag.VALUE)

    def parsed_date_and_time_value(self) -> datetime:
        return DateUtils.parse_date_and_time_picker_value(self.date_and_time_value())

    def set_select_date(self, target_date: date) -> None:
        logger.info("Setting date through date picker: target_date='%s'", target_date)
        self.select_date_input.click()
        logger.info("Selecting date picker month: value='%s'", target_date.month - 1)
        Select(Waiter.visible(self.month_select_locator)).select_by_value(str(target_date.month - 1))
        logger.info("Selecting date picker year: value='%s'", target_date.year)
        Select(Waiter.visible(self.year_select_locator)).select_by_value(str(target_date.year))
        self._select_day(target_date)

    def _select_day(self, target_date: date) -> None:
        day_locator = (
            By.XPATH,
            "//div[contains(@class, 'react-datepicker__day') "
            "and not(contains(@class, 'react-datepicker__day--outside-month')) "
            f"and normalize-space()={LocatorUtils.xpath_literal(str(target_date.day))}]",
        )
        ElementFactory.button(day_locator, f"Date picker day {target_date.day}").click()
