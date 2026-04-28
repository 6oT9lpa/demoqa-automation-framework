from datetime import date, datetime

from framework.core import Browser, ConfigManager
from framework.pages.date_picker_page import DatePickerPage
from framework.pages.left_menu_page import LeftMenuPage
from framework.pages.main_page import MainPage
from tests.utils import LogClass, log


def test_date_picker(browser) -> None:
    base_url = ConfigManager().config.base_url
    today = date.today()

    log(LogClass.INFO, "Test started: Date Picker")
    log(LogClass.INFO, f"Opening main page: url={base_url}")
    Browser().open(base_url)
    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened"
    log(LogClass.INFO, "Main page is opened")

    log(LogClass.INFO, "Opening Widgets section")
    main_page.open_widgets()
    left_menu_page = LeftMenuPage()
    assert left_menu_page.is_opened(), "Widgets page is not opened"
    log(LogClass.INFO, "Widgets section is opened")

    log(LogClass.INFO, "Opening Date Picker page from left menu")
    left_menu_page.open_date_picker()
    date_picker_page = DatePickerPage()
    assert date_picker_page.is_opened(), "Date Picker page is not opened"
    log(LogClass.INFO, "Date Picker page is opened")

    actual_select_date = date_picker_page.select_date_value()
    expected_select_date = date_picker_page.expected_select_date_value(today)
    log(LogClass.INFO, f"Select Date value: actual='{actual_select_date}', expected='{expected_select_date}'")
    assert actual_select_date == expected_select_date

    actual_date_time = date_picker_page.parsed_date_and_time_value()
    now = datetime.now().replace(second=0, microsecond=0)
    date_time_difference_seconds = abs((actual_date_time - now).total_seconds())
    log(
        LogClass.INFO,
        f"Date And Time value: actual='{date_picker_page.date_and_time_value()}', "
        f"expected_date='{today}', time_difference_seconds={date_time_difference_seconds}",
    )
    assert actual_date_time.date() == today
    assert date_time_difference_seconds <= 120

    target_leap_day = _nearest_future_february_29(today)
    expected_leap_day_value = date_picker_page.expected_select_date_value(target_leap_day)
    log(LogClass.INFO, f"Setting nearest February 29 through calendar: target='{expected_leap_day_value}'")
    date_picker_page.set_select_date(target_leap_day)

    actual_leap_day_value = date_picker_page.select_date_value()
    log(LogClass.INFO, f"Select Date after calendar choice: actual='{actual_leap_day_value}', expected='{expected_leap_day_value}'")
    assert actual_leap_day_value == expected_leap_day_value

    log(LogClass.INFO, "Test finished successfully: Date Picker")


def _nearest_future_february_29(start_date: date) -> date:
    year = start_date.year
    while True:
        if _is_leap_year(year):
            leap_day = date(year, 2, 29)
            if leap_day >= start_date:
                return leap_day
        year += 1


def _is_leap_year(year: int) -> bool:
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
