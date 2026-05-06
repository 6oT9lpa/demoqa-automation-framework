from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.pages.base_page import BasePage


class MainPage(BasePage):
    _LOGO_LOCATOR = (By.CSS_SELECTOR, "header img")

    logo_image = ElementFactory.image(_LOGO_LOCATOR, "DemoQA logo image")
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

    def __init__(self) -> None:
        super().__init__(self._LOGO_LOCATOR, "Main page")

    def open_alerts_frame_windows(self) -> None:
        self.alerts_frame_windows_card.click_by_js()

    def open_elements(self) -> None:
        self.elements_card.click_by_js()

    def open_widgets(self) -> None:
        self.widgets_card.click_by_js()
