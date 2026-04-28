from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.pages.base_page import BasePage
from framework.utils.js_actions import JsActions


class AlertsFrameWindowsPage(BasePage):
    alerts_menu_item = ElementFactory.button(
        (By.XPATH, "//a[@href='/alerts'][.//span[normalize-space()='Alerts']]"),
        "Alerts menu item",
    )

    @property
    def unique_element(self):
        return self.alerts_menu_item

    def open_alerts(self) -> None:
        element = self.alerts_menu_item.find_element()
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        JsActions.click(element)
