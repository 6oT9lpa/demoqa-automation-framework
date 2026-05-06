from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from framework.core.browser import Browser
from framework.elements import ElementFactory
from framework.core.logger import get_logger
from framework.pages.base_page import BasePage
from framework.utils.waiter import Waiter

logger = get_logger(__name__)


class FramesPage(BasePage):
    _HEADER_LOCATOR = (By.XPATH, "//*[@id='framesWrapper']//*[normalize-space()='Frames']")

    header = ElementFactory.text(_HEADER_LOCATOR, "Frames page header")

    def __init__(self) -> None:
        super().__init__(self._HEADER_LOCATOR, "Frames page")

    def upper_frame_text(self) -> str:
        return self._frame_text("frame1")

    def lower_frame_text(self) -> str:
        return self._frame_text("frame2")

    def _frame_text(self, frame_id: str) -> str:
        try:
            logger.info("Switching to frame: frame='%s'", frame_id)
            Waiter.until(EC.frame_to_be_available_and_switch_to_it((By.ID, frame_id)))
            text = Waiter.visible((By.ID, "sampleHeading")).text
            logger.info("Frame text received: frame='%s', text='%s'", frame_id, text)
            return text
        finally:
            Browser().get_driver().switch_to.default_content()
