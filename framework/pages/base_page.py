from abc import ABC, abstractmethod

from selenium.webdriver.remote.webdriver import WebDriver

from framework.core.browser import Browser
from framework.core.log_messages import InfoMessages
from framework.core.logger import get_logger
from framework.elements.base_element import BaseElement

logger = get_logger(__name__)


class BasePage(ABC):
    @property
    @abstractmethod
    def unique_element(self) -> BaseElement:
        raise NotImplementedError("Page object must define a unique page element.")

    @property
    def driver(self) -> WebDriver:
        return Browser().driver

    def is_opened(self) -> bool:
        logger.info(
            InfoMessages.PAGE_OPEN_CHECK.format(
                object_name=self.__class__.__name__,
                element_name=self.unique_element.name,
            )
        )
        opened = self.unique_element.is_displayed()
        logger.info(InfoMessages.PAGE_OPEN_RESULT.format(object_name=self.__class__.__name__, opened=opened))
        return opened
