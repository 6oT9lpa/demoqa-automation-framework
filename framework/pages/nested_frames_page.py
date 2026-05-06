from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from framework.constants import HtmlTag
from framework.core.browser import Browser
from framework.elements import ElementFactory
from framework.core.logger import get_logger
from framework.pages.base_page import BasePage
from framework.utils.text_utils import TextUtils
from framework.utils.waiter import Waiter

logger = get_logger(__name__)


class NestedFramesPage(BasePage):
    _HEADER_LOCATOR = (By.XPATH, "//*[@id='framesWrapper']//*[normalize-space()='Nested Frames']")

    DIRECT_BODY_TEXT_SCRIPT = """
        return Array.from(document.body.childNodes)
            .filter((node) => node.nodeType === Node.TEXT_NODE)
            .map((node) => node.textContent.trim())
            .filter(Boolean)
            .join(" ");
    """
    BODY_TEXT_SCRIPT = "return document.body.textContent;"

    header = ElementFactory.text(_HEADER_LOCATOR, "Nested frames page header")

    def __init__(self) -> None:
        super().__init__(self._HEADER_LOCATOR, "Nested frames page")

    def parent_frame_text(self) -> str:
        try:
            logger.info("Switching to frame: frame='%s'", "frame1")
            Waiter.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "frame1")))
            text = self._direct_body_text()
            logger.info("Frame text received: frame='%s', text='%s'", "frame1", text)
            return text
        finally:
            Browser().get_driver().switch_to.default_content()

    def child_frame_text(self) -> str:
        try:
            logger.info("Switching to frame: frame='%s'", "frame1")
            Waiter.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "frame1")))
            logger.info("Switching to frame: frame='%s'", "child iframe")
            Waiter.until(EC.frame_to_be_available_and_switch_to_it((By.TAG_NAME, HtmlTag.IFRAME)))
            text = self._body_text()
            logger.info("Frame text received: frame='%s', text='%s'", "child iframe", text)
            return text
        finally:
            Browser().get_driver().switch_to.default_content()

    def _direct_body_text(self) -> str:
        Waiter.present((By.TAG_NAME, HtmlTag.BODY))
        return self._wait_for_body_text(self.DIRECT_BODY_TEXT_SCRIPT)

    def _body_text(self) -> str:
        Waiter.present((By.TAG_NAME, HtmlTag.BODY))
        return self._wait_for_body_text(self.BODY_TEXT_SCRIPT)

    def _wait_for_body_text(self, script: str) -> str:
        def _text_is_present(driver) -> str | bool:
            text = TextUtils.normalize(driver.execute_script(script) or "")
            return text or False

        return Waiter.until(_text_is_present)
