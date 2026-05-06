from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.pages.base_page import BasePage
from framework.utils.alert import AlertUtils


class AlertsPage(BasePage):
    _HEADER_LOCATOR = (By.XPATH, "//*[@id='javascriptAlertsWrapper']//*[normalize-space()='Alerts']")

    header = ElementFactory.text(_HEADER_LOCATOR, "Alerts page header")
    simple_alert_button = ElementFactory.button((By.ID, "alertButton"), "Simple alert button")
    confirm_alert_button = ElementFactory.button((By.ID, "confirmButton"), "Confirm alert button")
    timer_alert_button = ElementFactory.button((By.ID, "timerAlertButton"), "Timer alert button")
    prompt_alert_button = ElementFactory.button((By.ID, "promtButton"), "Prompt alert button")
    confirm_result = ElementFactory.text((By.ID, "confirmResult"), "Confirm result text")
    prompt_result = ElementFactory.text((By.ID, "promptResult"), "Prompt result text")

    def __init__(self) -> None:
        super().__init__(self._HEADER_LOCATOR, "Alerts page")

    def open_simple_alert(self) -> None:
        self.simple_alert_button.click()

    def open_timer_alert(self) -> None:
        self.timer_alert_button.click()

    def open_confirm_alert(self) -> None:
        self.confirm_alert_button.click()

    def open_prompt_alert(self) -> None:
        self.prompt_alert_button.click()

    def alert_text(self, timeout=None) -> str:
        return AlertUtils.text(timeout)

    def accept_alert(self) -> None:
        AlertUtils.accept()

    def type_prompt_text_and_accept(self, text: str) -> None:
        AlertUtils.type_text_and_accept(text)

    def confirm_result_text(self) -> str:
        return self.confirm_result.text()

    def prompt_result_text(self) -> str:
        return self.prompt_result.text()
