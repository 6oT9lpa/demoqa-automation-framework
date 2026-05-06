from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from framework.elements import ElementFactory
from framework.core.log_messages import InfoMessages
from framework.core.logger import get_logger
from framework.pages.base_page import BasePage
from framework.utils.waiter import Waiter

logger = get_logger(__name__)


class AlertsPage(BasePage):
    header = ElementFactory.text(
        (By.XPATH, "//*[@id='javascriptAlertsWrapper']//*[normalize-space()='Alerts']"),
        "Alerts page header",
    )
    simple_alert_button = ElementFactory.button((By.ID, "alertButton"), "Simple alert button")
    confirm_alert_button = ElementFactory.button((By.ID, "confirmButton"), "Confirm alert button")
    timer_alert_button = ElementFactory.button((By.ID, "timerAlertButton"), "Timer alert button")
    prompt_alert_button = ElementFactory.button((By.ID, "promtButton"), "Prompt alert button")
    confirm_result = ElementFactory.text((By.ID, "confirmResult"), "Confirm result text")
    prompt_result = ElementFactory.text((By.ID, "promptResult"), "Prompt result text")

    @property
    def unique_element(self):
        return self.header

    def open_simple_alert(self) -> None:
        self.simple_alert_button.click()

    def open_timer_alert(self) -> None:
        self.timer_alert_button.click()

    def open_confirm_alert(self) -> None:
        self.confirm_alert_button.click()

    def open_prompt_alert(self) -> None:
        self.prompt_alert_button.click()

    def alert_text(self, timeout=None) -> str:
        logger.info(InfoMessages.ALERT_WAIT.format(timeout=timeout))
        text = Waiter.until(EC.alert_is_present(), timeout=timeout).text
        logger.info(InfoMessages.ALERT_TEXT.format(text=text))
        return text

    def accept_alert(self) -> None:
        logger.info(InfoMessages.ALERT_ACCEPT)
        Waiter.until(EC.alert_is_present()).accept()
        logger.info(InfoMessages.ALERT_ACCEPTED)

    def type_prompt_text_and_accept(self, text: str) -> None:
        logger.info(InfoMessages.ALERT_TYPE_AND_ACCEPT.format(text=text))
        alert = Waiter.until(EC.alert_is_present())
        alert.send_keys(text)
        alert.accept()
        logger.info(InfoMessages.ALERT_ACCEPTED)
