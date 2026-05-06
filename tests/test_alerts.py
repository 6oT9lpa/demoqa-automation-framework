from uuid import uuid4

from framework.core import Browser, ConfigManager, TestDataManager as TestData
from framework.pages.alerts_page import AlertsPage
from framework.pages.left_menu_page import LeftMenuPage
from framework.pages.main_page import MainPage


def test_alerts(browser) -> None:
    alerts_data = TestData().get("alerts")
    prompt_text = f"Autotest {uuid4().hex[:8]}"
    base_url = ConfigManager().config.base_url

    Browser().open(base_url)
    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened"

    main_page.open_alerts_frame_windows()
    left_menu_page = LeftMenuPage()
    assert left_menu_page.is_opened(), "Alerts, Frame & Windows page is not opened"

    left_menu_page.open_alerts()
    alerts_page = AlertsPage()
    assert alerts_page.is_opened(), "Alerts form is not opened"

    alerts_page.open_simple_alert()
    simple_alert_text = alerts_page.alert_text()
    assert simple_alert_text == alerts_data["simple_alert_text"]
    alerts_page.accept_alert()

    alerts_page.open_timer_alert()
    timer_alert_text = alerts_page.alert_text(timeout=5)
    assert timer_alert_text == alerts_data["timer_alert_text"]
    alerts_page.accept_alert()

    alerts_page.open_confirm_alert()
    confirm_alert_text = alerts_page.alert_text()
    assert confirm_alert_text == alerts_data["confirm_alert_text"]
    alerts_page.accept_alert()

    actual_result = alerts_page.confirm_result.text()
    assert actual_result == alerts_data["confirm_result_text"]

    alerts_page.open_prompt_alert()

    actual_prompt_alert_text = alerts_page.alert_text()
    expected_prompt_alert_text = alerts_data["prompt_alert_text"]
    assert actual_prompt_alert_text == expected_prompt_alert_text

    alerts_page.type_prompt_text_and_accept(prompt_text)

    actual_prompt_result_text = alerts_page.prompt_result.text()
    expected_prompt_result_text = alerts_data["prompt_result_template"].format(name=prompt_text)
    assert actual_prompt_result_text == expected_prompt_result_text
