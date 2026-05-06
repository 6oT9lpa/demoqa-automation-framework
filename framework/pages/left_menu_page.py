from typing import TypedDict

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By

from framework.core.browser import Browser
from framework.core.logger import get_logger
from framework.elements import ElementFactory
from framework.pages.base_page import BasePage
from framework.utils.locator_utils import LocatorUtils

logger = get_logger(__name__)


class MenuItem(TypedDict):
    href: str
    name: str
    group: str


class LeftMenuPage(BasePage):
    ELEMENTS_GROUP = "Elements"
    ALERTS_FRAME_WINDOWS_GROUP = "Alerts, Frame & Windows"
    WIDGETS_GROUP = "Widgets"

    _LEFT_MENU_LOCATOR = (By.CSS_SELECTOR, ".left-pannel")

    _MENU_ITEMS: dict[str, MenuItem] = {
        "alerts": {
            "href": "/alerts",
            "name": "Alerts",
            "group": ALERTS_FRAME_WINDOWS_GROUP,
        },
        "nested_frames": {
            "href": "/nestedframes",
            "name": "Nested Frames",
            "group": ALERTS_FRAME_WINDOWS_GROUP,
        },
        "frames": {
            "href": "/frames",
            "name": "Frames",
            "group": ALERTS_FRAME_WINDOWS_GROUP,
        },
        "browser_windows": {
            "href": "/browser-windows",
            "name": "Browser Windows",
            "group": ALERTS_FRAME_WINDOWS_GROUP,
        },
        "web_tables": {
            "href": "/webtables",
            "name": "Web Tables",
            "group": ELEMENTS_GROUP,
        },
        "links": {
            "href": "/links",
            "name": "Links",
            "group": ELEMENTS_GROUP,
        },
        "upload_download": {
            "href": "/upload-download",
            "name": "Upload and Download",
            "group": ELEMENTS_GROUP,
        },
        "date_picker": {
            "href": "/date-picker",
            "name": "Date Picker",
            "group": WIDGETS_GROUP,
        },
        "slider": {
            "href": "/slider",
            "name": "Slider",
            "group": WIDGETS_GROUP,
        },
        "progress_bar": {
            "href": "/progress-bar",
            "name": "Progress Bar",
            "group": WIDGETS_GROUP,
        },
    }

    _left_menu = ElementFactory.text(
        _LEFT_MENU_LOCATOR,
        "Left menu",
    )

    def __init__(self) -> None:
        super().__init__(
            self._LEFT_MENU_LOCATOR,
            "Left menu page",
        )

    def open_alerts(self) -> None:
        self._open_menu_item("alerts")

    def open_nested_frames(self) -> None:
        self._open_menu_item("nested_frames")

    def open_frames(self) -> None:
        self._open_menu_item("frames")

    def open_browser_windows(self) -> None:
        self._open_menu_item("browser_windows")

    def open_web_tables(self) -> None:
        self._open_menu_item("web_tables")

    def open_links(self) -> None:
        self._open_menu_item("links")

    def open_upload_and_download(self) -> None:
        self._open_menu_item("upload_download")

    def open_date_picker(self) -> None:
        self._open_menu_item("date_picker")

    def open_slider(self) -> None:
        self._open_menu_item("slider")

    def open_progress_bar(self) -> None:
        self._open_menu_item("progress_bar")

    def _open_menu_item(self, item_key: str) -> None:
        item: MenuItem = self._MENU_ITEMS[item_key]

        logger.info(
            "Opening left menu item: group='%s', item='%s', href='%s'",
            item["group"],
            item["name"],
            item["href"],
        )
        locator = self._menu_item_locator(item["href"])

        if (
            item["group"]
            and not self._is_element_displayed(locator)
        ):
            self._expand_group(item["group"])

        ElementFactory.button(
            locator,
            item["name"],
        ).click_by_js()

    def _expand_group(self, group_name: str) -> None:
        logger.info("Expanding left menu group: group='%s'", group_name)

        locator = (
            By.XPATH,
            "//div[contains(@class, 'header-wrapper')]"
            f"[.//div[contains(@class, 'header-text') "
            f"and normalize-space()={LocatorUtils.xpath_literal(group_name)}]]",
        )

        ElementFactory.button(
            locator,
            f"{group_name} menu group header",
        ).click_by_js()

    @staticmethod
    def _menu_item_locator(href: str) -> tuple[str, str]:
        return (
            By.XPATH,
            f"//a[@href={LocatorUtils.xpath_literal(href)}]",
        )

    def _is_element_displayed(
        self,
        locator: tuple[str, str],
    ) -> bool:
        try:
            return any(
                element.is_displayed()
                for element in Browser()
                .get_driver()
                .find_elements(*locator)
            )

        except StaleElementReferenceException:
            return False
