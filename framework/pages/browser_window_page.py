from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.pages.base_page import BasePage


class BrowserWindowsPage(BasePage):
    _HEADER_LOCATOR = (By.XPATH, "//*[@id='browserWindows']//*[normalize-space()='Browser Windows']")

    header = ElementFactory.text(_HEADER_LOCATOR, "Browser windows page header")
    new_tab_button = ElementFactory.button((By.ID, "tabButton"), "New Tab button")

    def __init__(self) -> None:
        super().__init__(self._HEADER_LOCATOR, "Browser windows page")

    def open_new_tab(self) -> None:
        self.new_tab_button.click()
