from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.pages.base_page import BasePage


class LinksPage(BasePage):
    _HEADER_LOCATOR = (By.XPATH, "//*[@id='linkWrapper']//*[normalize-space()='Links']")

    header = ElementFactory.text(
        _HEADER_LOCATOR,
        "Links page header",
    )
    simple_link = ElementFactory.button(
        (By.XPATH, "//a[@id='simpleLink']"),
        "Home button",
    )

    def __init__(self) -> None:
        super().__init__(self._HEADER_LOCATOR, "Links page")

    def open_home_page(self) -> None:
        self.simple_link.click_by_js()

    def open_home_link(self) -> None:
        self.open_home_page()
