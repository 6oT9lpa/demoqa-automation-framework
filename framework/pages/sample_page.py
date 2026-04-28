from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.pages.base_page import BasePage


class SamplePage(BasePage):
    heading = ElementFactory.text((By.ID, "sampleHeading"), "Sample page heading")

    @property
    def unique_element(self):
        return self.heading

    def heading_text(self) -> str:
        return self.heading.text()
