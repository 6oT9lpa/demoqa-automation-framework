from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.pages.base_page import BasePage


class BrowserWindowsPage(BasePage):
    header = ElementFactory.text(
        (By.XPATH, "//*[@id='browserWindows']//*[normalize-space()='Browser Windows']"),
        "Browser windows page header",
    )
    new_tab_button = ElementFactory.button((By.ID, "tabButton"), "New Tab button")

    @property
    def unique_element(self):
        return self.header

    def open_new_tab(self) -> None:
        self.new_tab_button.click()
