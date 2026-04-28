from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.pages.base_page import BasePage
from framework.utils.js_actions import JsActions


class MainPage(BasePage):
    logo_image = ElementFactory.image((By.CSS_SELECTOR, "header img"), "DemoQA logo image")
    alerts_frame_windows_card = ElementFactory.button(
        (
            By.XPATH,
            "//a[@href='/alertsWindows']",
        ),
        "Alerts, Frame & Windows card",
    )
    elements_card = ElementFactory.button(
        (
            By.XPATH,
            "//a[@href='/elements']",
        ),
        "Elements card",
    )
    widgets_card = ElementFactory.button(
         (
            By.XPATH,
            "//a[@href='/widgets']",
        ),
        "Widgets card",
    )

    @property
    def unique_element(self):
        return self.logo_image

    def open_alerts_frame_windows(self) -> None:
        element = self.alerts_frame_windows_card.find_element()
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        JsActions.click(element)

    def open_elements(self) -> None:
        element = self.elements_card.find_element()
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        JsActions.click(element)

    def open_widgets(self) -> None:
        element = self.widgets_card.find_element()
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        JsActions.click(element)
