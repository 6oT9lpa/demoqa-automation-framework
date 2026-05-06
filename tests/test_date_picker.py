from datetime import date, datetime

from framework.core import Browser, ConfigManager
from framework.pages.date_picker_page import DatePickerPage
from framework.pages.left_menu_page import LeftMenuPage
from framework.pages.main_page import MainPage


def test_date_picker(browser, step) -> None:
    base_url = ConfigManager().config.base_url
    today = date.today()

    step("1. Open main page")
    Browser().open(base_url)
    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened"

    step("2. Open Date Picker form")
    main_page.open_widgets()
    left_menu_page = LeftMenuPage()
    assert left_menu_page.is_opened(), "Widgets page is not opened"

    left_menu_page.open_date_picker()
    date_picker_page = DatePickerPage()
    assert date_picker_page.is_opened(), "Date Picker page is not opened"

    step("3. Check current date and time values")
    actual_select_date = date_picker_page.select_date_value()
    expected_select_date = date_picker_page.expected_select_date_value(today)
    assert actual_select_date == expected_select_date

    actual_date_time = date_picker_page.parsed_date_and_time_value()
    now = datetime.now().replace(second=0, microsecond=0)
    date_time_difference_seconds = abs((actual_date_time - now).total_seconds())
    assert actual_date_time.date() == today
    assert date_time_difference_seconds <= 120

    target_leap_day = _nearest_future_february_29(today)
    expected_leap_day_value = date_picker_page.expected_select_date_value(target_leap_day)
    step("4. Set nearest future February 29")
    date_picker_page.set_select_date(target_leap_day)

    actual_leap_day_value = date_picker_page.select_date_value()
    assert actual_leap_day_value == expected_leap_day_value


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
