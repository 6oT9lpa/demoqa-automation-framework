import time

from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.pages.base_page import BasePage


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
        return int(self.progress_bar.find_present_element().get_attribute("aria-valuenow"))

    def stop_when_value_reaches(self, target_value: int, timeout: int = 10) -> int:
        self.start()
        deadline = time.monotonic() + timeout

        while time.monotonic() < deadline:
            if self.value() >= target_value:
                self.stop()
                return self.value()
            time.sleep(0.02)

        self.stop()
        return self.value()
