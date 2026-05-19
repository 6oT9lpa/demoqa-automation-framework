from framework.core.browser import Browser
from framework.core.settings import ConfigManager
from framework.core.settings import TestDataManager as TestData

from framework.pages.alerts_page import AlertsPage
from framework.pages.left_menu_page import LeftMenuPage
from framework.pages.main_page import MainPage
from framework.utils.alert import AlertUtils
from framework.utils.random_data import RandomData


def test_alerts(browser, step) -> None:
    alerts_data = TestData().alerts
    prompt_text = RandomData.readable_text()
    base_url = ConfigManager().config.base_url

    step("Open main page")
    Browser().open(base_url)

    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened"

    step("Open Alerts form")
    main_page.open_alerts_frame_windows()

    left_menu_page = LeftMenuPage()
    assert left_menu_page.is_opened(), "Alerts, Frame & Windows page is not opened"

    left_menu_page.open_alerts()

    alerts_page = AlertsPage()
    assert alerts_page.is_opened(), "Alerts form is not opened"

    step("Check simple alert")
    alerts_page.open_simple_alert()

    actual_simple_alert_text = AlertUtils.text()
    expected_simple_alert_text = alerts_data.simple_alert_text
    assert actual_simple_alert_text == expected_simple_alert_text

    AlertUtils.accept()

    step("Check timer alert")
    alerts_page.open_timer_alert()

    actual_timer_alert_text = AlertUtils.text(timeout=5.5)
    expected_timer_alert_text = alerts_data.timer_alert_text
    assert actual_timer_alert_text == expected_timer_alert_text

    AlertUtils.accept()

    step("Check confirm alert")
    alerts_page.open_confirm_alert()

    actual_confirm_alert_text = AlertUtils.text()
    expected_confirm_alert_text = alerts_data.confirm_alert_text
    assert actual_confirm_alert_text == expected_confirm_alert_text

    AlertUtils.accept()

    actual_confirm_result = alerts_page.confirm_result_text()
    expected_confirm_result = alerts_data.confirm_result_text
    assert actual_confirm_result == expected_confirm_result

    step("Check prompt alert")
    alerts_page.open_prompt_alert()

    actual_prompt_alert_text = AlertUtils.text()
    expected_prompt_alert_text = alerts_data.prompt_alert_text
    assert actual_prompt_alert_text == expected_prompt_alert_text

    AlertUtils.type_text_and_accept(prompt_text)

    actual_prompt_result_text = alerts_page.prompt_result_text()
    expected_prompt_result_text = alerts_data.prompt_result_template.format(name=prompt_text)
    assert actual_prompt_result_text == expected_prompt_result_text