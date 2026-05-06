from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.core.logger import get_logger
from framework.pages.base_page import BasePage
from framework.utils.waiter import Waiter

logger = get_logger(__name__)


class ProgressBarPage(BasePage):
    VALUE_TOLERANCE = 2
    _START_STOP_BUTTON_LOCATOR = (By.ID, "startStopButton")

    progress_bar = ElementFactory.text((By.CSS_SELECTOR, "#progressBar [role='progressbar']"), "Progress bar")
    start_stop_button = ElementFactory.button(_START_STOP_BUTTON_LOCATOR, "Start/Stop button")

    def __init__(self) -> None:
        super().__init__(self._START_STOP_BUTTON_LOCATOR, "Progress bar page")

    def start(self) -> None:
        self.start_stop_button.click()

    def stop(self) -> None:
        self.start_stop_button.click()

    def value(self) -> int:
        value = self._current_value()

        logger.info("Progress bar value received: value=%s", value)

        return value

    def has_value(self, expected: int) -> bool:
        actual = self.value()

        return (abs(actual - expected) <= self.VALUE_TOLERANCE)

    def stop_when_value_reaches(
        self,
        target_value: int,
        timeout: int = 10,
    ) -> int:
        logger.info("Starting progress bar and stopping at target: target=%s, timeout=%s", target_value, timeout)
        self.start()

        try:
            Waiter.until(
                lambda _: self._current_value() >= target_value,
                timeout=timeout,
            )
        finally:
            self.stop()

        return self.value()

    def _current_value(self) -> int:
        return int(self.progress_bar.get_present_attribute("aria-valuenow", should_log=False))
