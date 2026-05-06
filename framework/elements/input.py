from selenium.webdriver.common.keys import Keys

from framework.core.log_messages import InfoMessages
from framework.core.logger import get_logger
from framework.elements.base_element import BaseElement

logger = get_logger(__name__)


class Input(BaseElement):
    def type(self, text: str) -> None:
        logger.info(InfoMessages.INPUT_TYPE.format(name=self.name, locator=self.locator, text=text))
        self.find_element().send_keys(text)

    def clear(self) -> None:
        logger.info(InfoMessages.INPUT_CLEAR.format(name=self.name, locator=self.locator))
        self.find_element().clear()

    def clear_and_type(self, text: str) -> None:
        logger.info(InfoMessages.INPUT_CLEAR_AND_TYPE.format(name=self.name, locator=self.locator, text=text))
        element = self.find_element()
        element.clear()
        element.send_keys(text)

    def press_enter(self) -> None:
        logger.info(InfoMessages.INPUT_ENTER.format(name=self.name, locator=self.locator))
        self.find_element().send_keys(Keys.ENTER)
