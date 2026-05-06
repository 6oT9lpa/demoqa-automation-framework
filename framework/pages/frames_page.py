from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from framework.elements import ElementFactory
from framework.core.log_messages import InfoMessages
from framework.core.logger import get_logger
from framework.pages.base_page import BasePage
from framework.utils.waiter import Waiter

logger = get_logger(__name__)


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
            logger.info(InfoMessages.FRAME_SWITCH.format(frame=frame_id))
            Waiter.until(EC.frame_to_be_available_and_switch_to_it((By.ID, frame_id)))
            text = Waiter.visible((By.ID, "sampleHeading")).text
            logger.info(InfoMessages.FRAME_TEXT.format(frame=frame_id, text=text))
            return text
        finally:
            self.driver.switch_to.default_content()
