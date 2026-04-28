from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from framework.elements import ElementFactory
from framework.pages.base_page import BasePage
from framework.utils.waiter import Waiter


class NestedFramesPage(BasePage):
    header = ElementFactory.text(
        (By.XPATH, "//*[@id='framesWrapper']//*[normalize-space()='Nested Frames']"),
        "Nested frames page header",
    )

    @property
    def unique_element(self):
        return self.header

    def parent_frame_text(self) -> str:
        try:
            Waiter.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "frame1")))
            return Waiter.visible((By.TAG_NAME, "body")).text
        finally:
            self.driver.switch_to.default_content()

    def child_frame_text(self) -> str:
        try:
            Waiter.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "frame1")))
            Waiter.until(EC.frame_to_be_available_and_switch_to_it((By.TAG_NAME, "iframe")))
            return Waiter.visible((By.TAG_NAME, "body")).text
        finally:
            self.driver.switch_to.default_content()
