from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from framework.elements import ElementFactory
from framework.pages.base_page import BasePage
from framework.utils.waiter import Waiter


class FramesPage(BasePage):
    header = ElementFactory.text(
        (By.XPATH, "//*[@id='framesWrapper']//*[normalize-space()='Frames']"),
        "Frames page header",
    )

    @property
    def unique_element(self):
        return self.header

    def upper_frame_text(self) -> str:
        return self._frame_text("frame1")

    def lower_frame_text(self) -> str:
        return self._frame_text("frame2")

    def _frame_text(self, frame_id: str) -> str:
        try:
            Waiter.until(EC.frame_to_be_available_and_switch_to_it((By.ID, frame_id)))
            return Waiter.visible((By.ID, "sampleHeading")).text
        finally:
            self.driver.switch_to.default_content()
