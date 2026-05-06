from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from framework.core.browser import Browser
from framework.core.log_messages import InfoMessages, WarningMessages
from framework.core.logger import get_logger
from framework.utils.waiter import Locator, Waiter

logger = get_logger(__name__)


class BaseElement:
    def __init__(self, locator: Locator, name: str) -> None:
        self.locator = locator
        self.name = name

    def find_element(self) -> WebElement:
        return self._find_with_log("visible", Waiter.visible)

    def find_present_element(self) -> WebElement:
        return self._find_with_log("present", Waiter.present)

    def find_clickable_element(self) -> WebElement:
        return self._find_with_log("clickable", Waiter.clickable)

    def find_elements(self) -> list[WebElement]:
        logger.info(InfoMessages.ELEMENTS_SEARCH.format(name=self.name, locator=self.locator))
        elements = Browser().driver.find_elements(*self.locator)
        logger.info(InfoMessages.ELEMENTS_FOUND.format(name=self.name, locator=self.locator, count=len(elements)))
        return elements

    def click(self) -> None:
        logger.info(InfoMessages.ELEMENT_CLICK.format(name=self.name, locator=self.locator))

        def _click(driver: WebDriver) -> bool:
            try:
                for element in driver.find_elements(*self.locator):
                    if element.is_displayed():
                        element.click()
                        return True
            except StaleElementReferenceException:
                logger.warning(WarningMessages.ELEMENT_STALE_ON_CLICK.format(name=self.name, locator=self.locator))
                return False
            return False

        Waiter.until(_click)
        logger.info(InfoMessages.ELEMENT_CLICKED.format(name=self.name, locator=self.locator))

    def click_by_js(self) -> None:
        from framework.utils.js_actions import JsActions

        element = self.find_element()
        self.scroll_into_view(element)
        logger.info(InfoMessages.ELEMENT_JS_CLICK.format(name=self.name, locator=self.locator))
        JsActions.click(element)
        logger.info(InfoMessages.ELEMENT_JS_CLICKED.format(name=self.name, locator=self.locator))

    def scroll_into_view(self, element: WebElement | None = None) -> None:
        logger.info(InfoMessages.ELEMENT_SCROLL.format(name=self.name, locator=self.locator))
        Browser().driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element or self.find_element(),
        )

    def text(self) -> str:
        text = self.find_element().text
        logger.info(InfoMessages.ELEMENT_TEXT.format(name=self.name, locator=self.locator, text=text))
        return text

    def get_attribute(self, attribute_name: str) -> str | None:
        value = self.find_element().get_attribute(attribute_name)
        logger.info(
            InfoMessages.ELEMENT_ATTRIBUTE.format(
                name=self.name,
                locator=self.locator,
                attribute=attribute_name,
                value=value,
            )
        )
        return value

    def is_displayed(self) -> bool:
        displayed = Waiter.is_visible(self.locator)
        logger.info(InfoMessages.ELEMENT_DISPLAYED.format(name=self.name, locator=self.locator, displayed=displayed))
        return displayed

    def _find_with_log(self, condition: str, finder) -> WebElement:
        logger.info(
            InfoMessages.ELEMENT_SEARCH.format(
                name=self.name,
                locator=self.locator,
                condition=condition,
            )
        )
        element = finder(self.locator)
        logger.info(
            InfoMessages.ELEMENT_FOUND.format(
                name=self.name,
                locator=self.locator,
                condition=condition,
            )
        )
        return element
