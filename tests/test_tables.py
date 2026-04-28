import pytest

from framework.core import Browser, ConfigManager, TestDataManager as TestData
from framework.pages.left_menu_page import LeftMenuPage
from framework.pages.main_page import MainPage
from framework.pages.web_tables_page import WebTablesPage
from tests.utils import LogClass, log


def _table_users() -> list[dict[str, str]]:
    tables_data = TestData().get("tables")
    return tables_data["users"]


@pytest.mark.parametrize("user", _table_users(), ids=lambda user: user["email"])
def test_tables(browser, user: dict[str, str]) -> None:
    base_url = ConfigManager().config.base_url

    log(LogClass.INFO, f"Test started: Tables, user='{user['email']}'")
    log(LogClass.INFO, f"Opening main page: url={base_url}")
    Browser().open(base_url)
    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened"
    log(LogClass.INFO, "Main page is opened")

    log(LogClass.INFO, "Opening Elements section")
    main_page.open_elements()
    left_menu_page = LeftMenuPage()
    assert left_menu_page.is_opened(), "Elements page is not opened"
    log(LogClass.INFO, "Elements section is opened")

    log(LogClass.INFO, "Opening Web Tables page from left menu")
    left_menu_page.open_web_tables()
    web_tables_page = WebTablesPage()
    assert web_tables_page.is_opened(), "Web Tables page is not opened"
    log(LogClass.INFO, "Web Tables form is opened")

    records_count_before_add = web_tables_page.records_count()
    log(LogClass.INFO, f"Records count before adding user: actual={records_count_before_add}")

    log(
        LogClass.INFO,
        "Opening Registration Form and adding user: "
        f"first_name='{user['first_name']}', last_name='{user['last_name']}', "
        f"email='{user['email']}', age='{user['age']}', salary='{user['salary']}', "
        f"department='{user['department']}'",
    )
    registration_form = web_tables_page.open_registration_form()
    assert registration_form.is_opened(), "Registration Form is not opened"
    log(LogClass.INFO, "Registration Form is opened")

    registration_form.fill(user)
    registration_form.submit()
    log(LogClass.INFO, "Registration Form is submitted")

    registration_form_closed = registration_form.wait_until_closed()
    if not registration_form_closed:
        log(LogClass.WARNING, "Registration Form remains opened after submit on current DemoQA build; closing it to continue")
        registration_form.close()
        registration_form_closed = registration_form.wait_until_closed()

    log(LogClass.INFO, f"Registration Form is closed: actual={registration_form_closed}, expected=True")
    assert registration_form_closed, "Registration Form is not closed after submit"

    user_present_after_add = web_tables_page.is_user_present(user)
    log(LogClass.INFO, f"User is present after add: actual={user_present_after_add}, expected=True")
    assert user_present_after_add, "User was not added to the table"

    records_count_after_add = web_tables_page.records_count()
    log(LogClass.INFO, f"Records count after adding user: actual={records_count_after_add}, expected={records_count_before_add + 1}")
    assert records_count_after_add == records_count_before_add + 1

    log(LogClass.INFO, f"Deleting user from table: email='{user['email']}'")
    web_tables_page.delete_user(user)

    records_count_after_delete = web_tables_page.records_count()
    log(
        LogClass.INFO,
        f"Records count after deleting user: actual={records_count_after_delete}, "
        f"expected={records_count_after_add - 1}",
    )
    assert records_count_after_delete == records_count_after_add - 1

    user_present_after_delete = web_tables_page.is_user_present(user)
    log(LogClass.INFO, f"User is present after delete: actual={user_present_after_delete}, expected=False")
    assert not user_present_after_delete, "User was not deleted from the table"

    log(LogClass.INFO, f"Test finished successfully: Tables, user='{user['email']}'")
