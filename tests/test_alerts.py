from uuid import uuid4

from framework.core import Browser, ConfigManager, TestDataManager as TestData
from framework.pages.alerts_frame_windows_page import AlertsFrameWindowsPage
from framework.pages.alerts_page import AlertsPage
from framework.pages.main_page import MainPage
from tests.utils import LogClass, log


def test_alerts(browser) -> None:
    alerts_data = TestData().get("alerts")
    prompt_text = f"Autotest {uuid4().hex[:8]}"
    base_url = ConfigManager().config.base_url

    log(LogClass.INFO, "Test started: Alerts")
    log(LogClass.INFO, f"Opening main page: url={base_url}")
    Browser().open(base_url)
    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened"
    log(LogClass.INFO, "Main page is opened")

    log(LogClass.INFO, "Opening Alerts, Frame & Windows section")
    main_page.open_alerts_frame_windows()
    alerts_frame_windows_page = AlertsFrameWindowsPage()
    assert alerts_frame_windows_page.is_opened(), "Alerts, Frame & Windows page is not opened"
    log(LogClass.INFO, "Alerts, Frame & Windows section is opened")

    log(LogClass.INFO, "Opening Alerts page from left menu")
    alerts_frame_windows_page.open_alerts()
    alerts_page = AlertsPage()
    assert alerts_page.is_opened(), "Alerts form is not opened"
    log(LogClass.INFO, "Alerts form is opened")

    log(LogClass.INFO, "Opening simple alert")
    alerts_page.open_simple_alert()
    simple_alert_text = alerts_page.alert_text()
    log(LogClass.INFO, f"Simple alert text: actual={simple_alert_text}")
    assert simple_alert_text == alerts_data["simple_alert_text"]
    alerts_page.accept_alert()
    log(LogClass.INFO, "Simple alert is accepted")

    log(LogClass.INFO, "Opening timer alert")
    alerts_page.open_timer_alert()
    timer_alert_text = alerts_page.alert_text(timeout=5)
    log(LogClass.INFO, f"Timer alert text: actual={timer_alert_text}")
    assert timer_alert_text == alerts_data["timer_alert_text"]
    alerts_page.accept_alert()
    log(LogClass.INFO, "Timer alert is accepted")

    log(LogClass.INFO, "Opening confirm alert")
    alerts_page.open_confirm_alert()
    confirm_alert_text = alerts_page.alert_text()
    log(LogClass.INFO, f"Confirm alert text: actual={confirm_alert_text}")
    assert confirm_alert_text == alerts_data["confirm_alert_text"]
    alerts_page.accept_alert()
    log(LogClass.INFO, "Confirm alert is accepted")

    actual_result = alerts_page.confirm_result.text()
    log(LogClass.INFO, f"Confirm result text: actual={actual_result}")

    assert actual_result == alerts_data["confirm_result_text"]
    
    log(LogClass.INFO, "Opening prompt alert")
    alerts_page.open_prompt_alert()

    actual_prompt_alert_text = alerts_page.alert_text()
    expected_prompt_alert_text = alerts_data["prompt_alert_text"]
    log(LogClass.INFO, f"Prompt alert text: actual='{actual_prompt_alert_text}', expected='{expected_prompt_alert_text}'")
    assert actual_prompt_alert_text == expected_prompt_alert_text

    log(LogClass.INFO, f"Typing prompt text and accepting alert: text='{prompt_text}'")
    alerts_page.type_prompt_text_and_accept(prompt_text)

    actual_prompt_result_text = alerts_page.prompt_result.text()
    expected_prompt_result_text = alerts_data["prompt_result_template"].format(name=prompt_text)
    log(LogClass.INFO, f"Prompt result text: actual='{actual_prompt_result_text}', expected='{expected_prompt_result_text}'")
    assert actual_prompt_result_text == expected_prompt_result_text

    log(LogClass.INFO, "Test finished successfully: Alerts")
