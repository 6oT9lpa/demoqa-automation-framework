import pytest

from framework.core.browser import Browser
from framework.core.settings import ConfigManager
from framework.core.settings import TestDataManager as TestData

from framework.models import UserData
from framework.pages.left_menu_page import LeftMenuPage
from framework.pages.main_page import MainPage
from framework.pages.web_tables_page import WebTablesPage
from framework.utils.waiter import Waiter


def _table_users() -> tuple[UserData, ...]:
    return TestData().tables.users


@pytest.mark.parametrize("user", _table_users(), ids=lambda user: user.email)
def test_tables(browser, user: UserData, step) -> None:
    base_url = ConfigManager().config.base_url

    step("Open main page")
    Browser().open(base_url)
    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened"

    step("Open Web Tables form")
    main_page.open_elements()
    left_menu_page = LeftMenuPage()
    assert left_menu_page.is_opened(), "Elements page is not opened"

    left_menu_page.open_web_tables()
    web_tables_page = WebTablesPage()
    assert web_tables_page.is_opened(), "Web Tables page is not opened"

    records_before_add = web_tables_page.records()

    step("Add user through registration form")
    registration_form = web_tables_page.open_registration_form()
    assert registration_form.is_opened(), "Registration Form is not opened"

    registration_form.fill(user)
    registration_form.submit()

    registration_form_closed = registration_form.wait_until_closed()
    if not registration_form_closed:
        registration_form.close()
        registration_form_closed = registration_form.wait_until_closed()

    assert registration_form_closed, "Registration Form is not closed after submit"

    step("Check user was added")
    Waiter.until(lambda _driver: user in web_tables_page.records())
    records_after_add = web_tables_page.records()
    assert user in records_after_add, "User was not added to the table"
    assert len(records_after_add) == len(records_before_add) + 1

    step("Delete user from table")
    web_tables_page.delete_user(user)

    step("Check user was deleted")
    Waiter.until(lambda _driver: user not in web_tables_page.records())
    records_after_delete = web_tables_page.records()
    assert len(records_after_delete) == len(records_after_add) - 1
    assert user not in records_after_delete, "User was not deleted from the table"
