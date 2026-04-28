from framework.core import Browser, ConfigManager, TestDataManager as TestData
from framework.pages.frames_page import FramesPage
from framework.pages.left_menu_page import LeftMenuPage
from framework.pages.nested_frames_page import NestedFramesPage
from framework.pages.main_page import MainPage
from tests.utils import LogClass, log


def test_iframe(browser) -> None:
    iframes_data = TestData().get("iframes")
    base_url = ConfigManager().config.base_url

    log(LogClass.INFO, "Test started: IFrame")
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

    log(LogClass.INFO, "Opening Nested Frames page from left menu")
    left_menu_page.open_nested_frames()
    nested_frames_page = NestedFramesPage()
    assert nested_frames_page.is_opened(), "Nested Frames page is not opened"
    log(LogClass.INFO, "Nested Frames page is opened")

    parent_frame_text = nested_frames_page.parent_frame_text()
    expected_parent_frame_text = iframes_data["parent_frame_text"]
    log(LogClass.INFO, f"Parent frame text: actual='{parent_frame_text}', expected='{expected_parent_frame_text}'")
    assert parent_frame_text == expected_parent_frame_text

    child_frame_text = nested_frames_page.child_frame_text()
    expected_child_frame_text = iframes_data["child_frame_text"]
    log(LogClass.INFO, f"Child frame text: actual='{child_frame_text}', expected='{expected_child_frame_text}'")
    assert child_frame_text == expected_child_frame_text

    log(LogClass.INFO, "Opening Frames page from left menu")
    left_menu_page.open_frames()
    frames_page = FramesPage()
    assert frames_page.is_opened(), "Frames page is not opened"
    log(LogClass.INFO, "Frames page is opened")

    upper_frame_text = frames_page.upper_frame_text()
    lower_frame_text = frames_page.lower_frame_text()
    log(LogClass.INFO, f"Upper frame text: actual='{upper_frame_text}'")
    log(LogClass.INFO, f"Lower frame text: actual='{lower_frame_text}'")
    log(LogClass.INFO, f"Comparing frame texts: upper='{upper_frame_text}', lower='{lower_frame_text}'")
    assert upper_frame_text == lower_frame_text

    log(LogClass.INFO, "Test finished successfully: IFrame")
