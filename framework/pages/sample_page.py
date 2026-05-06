from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.pages.base_page import BasePage


class SamplePage(BasePage):
    _HEADING_LOCATOR = (By.ID, "sampleHeading")

    heading = ElementFactory.text(_HEADING_LOCATOR, "Sample page heading")

    def __init__(self) -> None:
        super().__init__(self._HEADING_LOCATOR, "Sample page")

    def heading_text(self) -> str:
        return self.heading.text()
