from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.pages.base_page import BasePage
from framework.utils.js_actions import JsActions


class LinksPage(BasePage):
    header = ElementFactory.text(
        (By.XPATH, "//*[@id='linkWrapper']//*[normalize-space()='Links']"),
        "Links page header",
    )
    simple_link = ElementFactory.button(
        (By.XPATH, "//a[@id='simpleLink']"),
        "Home button",
    )

    @property
    def unique_element(self):
        return self.header

    def open_home_page(self) -> None:
        element = self.simple_link.find_element()
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        JsActions.click(element)

    def open_home_link(self) -> None:
        self.open_home_page()
