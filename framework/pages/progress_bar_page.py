import time

from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.core.log_messages import InfoMessages
from framework.core.logger import get_logger
from framework.pages.base_page import BasePage
from framework.utils.waiter import Waiter

logger = get_logger(__name__)


class ProgressBarPage(BasePage):
    progress_bar = ElementFactory.text((By.CSS_SELECTOR, "#progressBar [role='progressbar']"), "Progress bar")
    start_stop_button = ElementFactory.button((By.ID, "startStopButton"), "Start/Stop button")

    @property
    def unique_element(self):
        return self.start_stop_button

    def start(self) -> None:
        self.start_stop_button.click()

    def stop(self) -> None:
        self.start_stop_button.click()

    def value(self) -> int:
        value = self._current_value()
        logger.info(InfoMessages.PROGRESS_VALUE.format(value=value))
        return value

    def stop_when_value_reaches(self, target_value: int, timeout: int = 10) -> int:
        logger.info(InfoMessages.PROGRESS_STOP_TARGET.format(target=target_value, timeout=timeout))
        self.start()
        deadline = time.monotonic() + timeout

        while time.monotonic() < deadline:
            if self._current_value() >= target_value:
                self.stop()
                return self.value()
            time.sleep(0.02)

        self.stop()
        return self.value()

    def _current_value(self) -> int:
        return int(Waiter.present(self.progress_bar.locator).get_attribute("aria-valuenow"))
