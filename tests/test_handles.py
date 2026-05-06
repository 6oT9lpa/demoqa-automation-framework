from framework.core.browser import Browser
from framework.core.settings import ConfigManager
from framework.core.settings import TestDataManager as TestData

from framework.pages.browser_window_page import BrowserWindowsPage
from framework.pages.left_menu_page import LeftMenuPage
from framework.pages.links_page import LinksPage
from framework.pages.main_page import MainPage
from framework.pages.sample_page import SamplePage
from framework.utils.window_actions import WindowActions


def test_handles(browser, step) -> None:
    handles_data = TestData().handles
    base_url = ConfigManager().config.base_url

    step("Open main page")
    Browser().open(base_url)
    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened"

    step("Open Browser Windows form")
    main_page.open_alerts_frame_windows()
    left_menu_page = LeftMenuPage()
    assert left_menu_page.is_opened(), "Alerts, Frame & Windows page is not opened"

    left_menu_page.open_browser_windows()
    browser_windows_page = BrowserWindowsPage()
    assert browser_windows_page.is_opened(), "Browser Windows form is not opened"

    browser_windows_handle = WindowActions.current_handle()
    old_handles = WindowActions.handles()
    browser_windows_page.open_new_tab()

    step("Switch to new sample tab")
    WindowActions.switch_to_new_window(old_handles)

    sample_page = SamplePage()
    assert sample_page.is_opened(), "Sample page is not opened in new tab"

    actual_sample_text = sample_page.heading_text()
    expected_sample_text = handles_data.sample_page_text
    assert actual_sample_text == expected_sample_text

    step("Close sample tab and return to Browser Windows")
    WindowActions.close_current_and_switch_to(browser_windows_handle)
    assert browser_windows_page.is_opened(), "Browser Windows form is not opened after closing sample tab"

    step("Open Links form")
    left_menu_page.open_links()
    links_page = LinksPage()
    assert links_page.is_opened(), "Links form is not opened"

    links_handle = WindowActions.current_handle()
    old_handles = WindowActions.handles()
    links_page.open_home_link()

    step("Switch to new home tab")
    WindowActions.switch_to_new_window(old_handles)

    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened in new tab"

    step("Switch back to Links form")
    WindowActions.switch_to(links_handle)

    assert links_page.is_opened(), "Links form is not opened after switching back"
