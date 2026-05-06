from framework.core import Browser, ConfigManager, TestDataManager as TestData
from framework.pages.browser_window_page import BrowserWindowsPage
from framework.pages.left_menu_page import LeftMenuPage
from framework.pages.links_page import LinksPage
from framework.pages.main_page import MainPage
from framework.pages.sample_page import SamplePage
from framework.utils import WindowActions
from tests.utils import LogClass, log


def test_handles(browser) -> None:
    handles_data = TestData().get("handles")
    base_url = ConfigManager().config.base_url

    log(LogClass.INFO, "Test started: Handles")
    log(LogClass.INFO, f"Opening main page: url={base_url}")
    Browser().open(base_url)
    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened"
    log(LogClass.INFO, "Main page is opened")

    log(LogClass.INFO, "Opening Alerts, Frame & Windows section")
    main_page.open_alerts_frame_windows()
    left_menu_page = LeftMenuPage()
    assert left_menu_page.is_opened(), "Alerts, Frame & Windows page is not opened"
    log(LogClass.INFO, "Alerts, Frame & Windows section is opened")

    log(LogClass.INFO, "Opening Browser Windows page from left menu")
    left_menu_page.open_browser_windows()
    browser_windows_page = BrowserWindowsPage()
    assert browser_windows_page.is_opened(), "Browser Windows form is not opened"
    log(LogClass.INFO, "Browser Windows form is opened")

    browser_windows_handle = WindowActions.current_handle()
    old_handles = WindowActions.handles()
    log(LogClass.INFO, f"Opening new tab: current_handle='{browser_windows_handle}', handles_before={len(old_handles)}")
    browser_windows_page.open_new_tab()

    expected_sample_path = handles_data["sample_url_path"]
    new_tab_handle = WindowActions.switch_to_new_window(old_handles)
    WindowActions.wait_for_url_contains(expected_sample_path)
    log(LogClass.INFO, f"Switched to new tab: handle='{new_tab_handle}', url='{browser.current_url}'")

    sample_page = SamplePage()
    assert sample_page.is_opened(), "Sample page is not opened in new tab"

    actual_sample_url = browser.current_url
    log(LogClass.INFO, f"Sample page URL: actual='{actual_sample_url}', expected_path='{expected_sample_path}'")
    assert actual_sample_url.endswith(expected_sample_path)

    actual_sample_text = sample_page.heading_text()
    expected_sample_text = handles_data["sample_page_text"]
    log(LogClass.INFO, f"Sample page text: actual='{actual_sample_text}', expected='{expected_sample_text}'")
    assert actual_sample_text == expected_sample_text

    sample_url = browser.current_url
    WindowActions.close_current_and_switch_to(browser_windows_handle)
    log(
        LogClass.INFO,
        f"Closed current tab: handle='{new_tab_handle}', url='{sample_url}'. "
        f"Switched to tab: handle='{browser_windows_handle}', url='{browser.current_url}'"
    )
    assert browser_windows_page.is_opened(), "Browser Windows form is not opened after closing sample tab"

    log(LogClass.INFO, "Opening Links page from left menu: Elements -> Links")
    left_menu_page.open_links()
    links_page = LinksPage()
    assert links_page.is_opened(), "Links form is not opened"
    log(LogClass.INFO, f"Links form is opened: url='{browser.current_url}'")

    links_handle = WindowActions.current_handle()
    old_handles = WindowActions.handles()
    log(LogClass.INFO, f"Opening Home link: current_handle='{links_handle}', handles_before={len(old_handles)}")
    links_page.open_home_link()

    home_tab_handle = WindowActions.switch_to_new_window(old_handles)
    WindowActions.wait_for_url(base_url)
    log(LogClass.INFO, f"Switched to Home tab: handle='{home_tab_handle}', url='{browser.current_url}'")

    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened in new tab"
    actual_home_url = browser.current_url
    log(LogClass.INFO, f"Home page is opened in new tab: actual_url='{actual_home_url}', expected_url='{base_url}'")
    assert actual_home_url.rstrip("/") == base_url.rstrip("/")

    log(LogClass.INFO, f"Switching back to Links tab: handle='{links_handle}'")
    WindowActions.switch_to(links_handle)
    log(LogClass.INFO, f"Switched back to Links tab: handle='{links_handle}', url='{browser.current_url}'")

    assert links_page.is_opened(), "Links form is not opened after switching back"
    log(LogClass.INFO, "Links form is opened after switching back")

    log(LogClass.INFO, "Test finished successfully: Handles")
