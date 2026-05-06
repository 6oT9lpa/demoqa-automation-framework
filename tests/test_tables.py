import pytest

from framework.core import Browser, ConfigManager, TestDataManager as TestData
from framework.models import UserData
from framework.pages.left_menu_page import LeftMenuPage
from framework.pages.main_page import MainPage
from framework.pages.web_tables_page import WebTablesPage


def _table_users() -> tuple[UserData, ...]:
    return TestData().tables.users


@pytest.mark.parametrize("user", _table_users(), ids=lambda user: user.email)
def test_tables(browser, user: UserData, step) -> None:
    base_url = ConfigManager().config.base_url

    step("1. Open main page")
    Browser().open(base_url)
    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened"

    step("2. Open Web Tables form")
    main_page.open_elements()
    left_menu_page = LeftMenuPage()
    assert left_menu_page.is_opened(), "Elements page is not opened"

    left_menu_page.open_web_tables()
    web_tables_page = WebTablesPage()
    assert web_tables_page.is_opened(), "Web Tables page is not opened"

    records_count_before_add = web_tables_page.records_count()

    step("3. Add user through registration form")
    registration_form = web_tables_page.open_registration_form()
    assert registration_form.is_opened(), "Registration Form is not opened"

    registration_form.fill(user)
    registration_form.submit()

    registration_form_closed = registration_form.wait_until_closed()
    if not registration_form_closed:
        registration_form.close()
        registration_form_closed = registration_form.wait_until_closed()

    assert registration_form_closed, "Registration Form is not closed after submit"

    step("3. Check user was added")
    user_present_after_add = web_tables_page.is_user_present(user)
    assert user_present_after_add, "User was not added to the table"

    records_count_after_add = web_tables_page.records_count()
    assert records_count_after_add == records_count_before_add + 1

    step("4. Delete user from table")
    web_tables_page.delete_user(user)

    step("5. Check user was deleted")
    records_count_after_delete = web_tables_page.records_count()
    assert records_count_after_delete == records_count_after_add - 1

    user_present_after_delete = web_tables_page.is_user_present(user)
    assert not user_present_after_delete, "User was not deleted from the table"
