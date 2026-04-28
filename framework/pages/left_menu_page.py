from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.pages.base_page import BasePage
from framework.utils.js_actions import JsActions
from framework.utils.locator_utils import xpath_literal


class LeftMenuPage(BasePage):
    ELEMENTS_GROUP = "Elements"
    ALERTS_FRAME_WINDOWS_GROUP = "Alerts, Frame & Windows"
    WIDGETS_GROUP = "Widgets"

    left_menu = ElementFactory.text((By.CSS_SELECTOR, ".left-pannel"), "Left menu")

    @property
    def unique_element(self):
        return self.left_menu

    def open_alerts(self) -> None:
        self.open_menu_item("/alerts", "Alerts", self.ALERTS_FRAME_WINDOWS_GROUP)

    def open_nested_frames(self) -> None:
        self.open_menu_item("/nestedframes", "Nested Frames", self.ALERTS_FRAME_WINDOWS_GROUP)

    def open_frames(self) -> None:
        self.open_menu_item("/frames", "Frames", self.ALERTS_FRAME_WINDOWS_GROUP)

    def open_browser_windows(self) -> None:
        self.open_menu_item("/browser-windows", "Browser Windows", self.ALERTS_FRAME_WINDOWS_GROUP)

    def open_web_tables(self) -> None:
        self.open_menu_item("/webtables", "Web Tables", self.ELEMENTS_GROUP)

    def open_webtables(self) -> None:
        self.open_web_tables()

    def open_links(self) -> None:
        self.open_menu_item("/links", "Links", self.ELEMENTS_GROUP)

    def open_upload_and_download(self) -> None:
        self.open_menu_item("/upload-download", "Upload and Download", self.ELEMENTS_GROUP)

    def open_date_picker(self) -> None:
        self.open_menu_item("/date-picker", "Date Picker", self.WIDGETS_GROUP)

    def open_slider(self) -> None:
        self.open_menu_item("/slider", "Slider", self.WIDGETS_GROUP)

    def open_progress_bar(self) -> None:
        self.open_menu_item("/progress-bar", "Progress Bar", self.WIDGETS_GROUP)

    def open_menu_item(self, href: str, name: str | None = None, group_name: str | None = None) -> None:
        locator = self._menu_item_locator(href)
        if group_name and not self._is_element_displayed(locator):
            self._expand_group(group_name)

        element = ElementFactory.button(locator, name or f"Menu item {href}").find_element()
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        JsActions.click(element)

    def _expand_group(self, group_name: str) -> None:
        locator = (
            By.XPATH,
            "//div[contains(@class, 'header-wrapper')]"
            f"[.//div[contains(@class, 'header-text') and normalize-space()={xpath_literal(group_name)}]]",
        )
        element = ElementFactory.button(locator, f"{group_name} menu group header").find_element()
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        JsActions.click(element)

    @staticmethod
    def _menu_item_locator(href: str) -> tuple[str, str]:
        return By.XPATH, f"//a[@href={xpath_literal(href)}]"

    def _is_element_displayed(self, locator: tuple[str, str]) -> bool:
        try:
            return any(element.is_displayed() for element in self.driver.find_elements(*locator))
        except StaleElementReferenceException:
            return False
