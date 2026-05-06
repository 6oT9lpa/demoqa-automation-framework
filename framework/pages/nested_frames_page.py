from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from framework.elements import ElementFactory
from framework.core.log_messages import InfoMessages
from framework.core.logger import get_logger
from framework.pages.base_page import BasePage
from framework.utils.waiter import Waiter

logger = get_logger(__name__)


class NestedFramesPage(BasePage):
    DIRECT_BODY_TEXT_SCRIPT = """
        return Array.from(document.body.childNodes)
            .filter((node) => node.nodeType === Node.TEXT_NODE)
            .map((node) => node.textContent.trim())
            .filter(Boolean)
            .join(" ");
    """
    BODY_TEXT_SCRIPT = "return document.body.textContent;"

    header = ElementFactory.text(
        (By.XPATH, "//*[@id='framesWrapper']//*[normalize-space()='Nested Frames']"),
        "Nested frames page header",
    )

    @property
    def unique_element(self):
        return self.header

    def parent_frame_text(self) -> str:
        try:
            logger.info(InfoMessages.FRAME_SWITCH.format(frame="frame1"))
            Waiter.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "frame1")))
            text = self._direct_body_text()
            logger.info(InfoMessages.FRAME_TEXT.format(frame="frame1", text=text))
            return text
        finally:
            self.driver.switch_to.default_content()

    def child_frame_text(self) -> str:
        try:
            logger.info(InfoMessages.FRAME_SWITCH.format(frame="frame1"))
            Waiter.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "frame1")))
            logger.info(InfoMessages.FRAME_SWITCH.format(frame="child iframe"))
            Waiter.until(EC.frame_to_be_available_and_switch_to_it((By.TAG_NAME, "iframe")))
            text = self._body_text()
            logger.info(InfoMessages.FRAME_TEXT.format(frame="child iframe", text=text))
            return text
        finally:
            self.driver.switch_to.default_content()

    def _direct_body_text(self) -> str:
        Waiter.present((By.TAG_NAME, "body"))
        return self._wait_for_body_text(self.DIRECT_BODY_TEXT_SCRIPT)

    def _body_text(self) -> str:
        Waiter.present((By.TAG_NAME, "body"))
        return self._wait_for_body_text(self.BODY_TEXT_SCRIPT)

    def _wait_for_body_text(self, script: str) -> str:
        def _text_is_present(driver) -> str | bool:
            text = self._normalize_text(driver.execute_script(script))
            return text or False

        return Waiter.until(_text_is_present)

    @staticmethod
    def _normalize_text(text: str | None) -> str:
        return " ".join((text or "").split())
