from abc import ABC, abstractmethod

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait

from framework.core.browser import Browser
from framework.core.log_messages import InfoMessages, WarningMessages
from framework.core.logger import get_logger
from framework.elements.base_element import BaseElement

logger = get_logger(__name__)


class BaseForm(ABC):
    @property
    @abstractmethod
    def unique_element(self) -> BaseElement:
        raise NotImplementedError("Form object must define a unique form element.")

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

    def is_closed(self) -> bool:
        logger.info(
            InfoMessages.FORM_CLOSED_CHECK.format(
                form_name=self.__class__.__name__,
                element_name=self.unique_element.name,
            )
        )
        elements = self.driver.find_elements(*self.unique_element.locator)
        closed = not any(element.is_displayed() for element in elements)
        logger.info(InfoMessages.FORM_CLOSED_RESULT.format(form_name=self.__class__.__name__, closed=closed))
        return closed

    def wait_until_closed(self, timeout: int = 2) -> bool:
        logger.info(InfoMessages.FORM_WAIT_CLOSED.format(form_name=self.__class__.__name__, timeout=timeout))
        try:
            closed = WebDriverWait(self.driver, timeout).until(lambda _driver: self.is_closed())
            logger.info(InfoMessages.FORM_WAIT_CLOSED_RESULT.format(form_name=self.__class__.__name__, closed=closed))
            return closed
        except TimeoutException:
            logger.warning(WarningMessages.FORM_NOT_CLOSED.format(form_name=self.__class__.__name__, timeout=timeout))
            return False
