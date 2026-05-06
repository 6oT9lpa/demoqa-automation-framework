from framework.core import Browser, ConfigManager, TestDataManager as TestData
from framework.pages.frames_page import FramesPage
from framework.pages.left_menu_page import LeftMenuPage
from framework.pages.nested_frames_page import NestedFramesPage
from framework.pages.main_page import MainPage


def test_iframe(browser) -> None:
    iframes_data = TestData().get("iframes")
    base_url = ConfigManager().config.base_url

    Browser().open(base_url)
    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened"

    main_page.open_alerts_frame_windows()
    left_menu_page = LeftMenuPage()
    assert left_menu_page.is_opened(), "Alerts, Frame & Windows page is not opened"

    left_menu_page.open_nested_frames()
    nested_frames_page = NestedFramesPage()
    assert nested_frames_page.is_opened(), "Nested Frames page is not opened"

    parent_frame_text = nested_frames_page.parent_frame_text()
    expected_parent_frame_text = iframes_data["parent_frame_text"]
    assert parent_frame_text == expected_parent_frame_text

    child_frame_text = nested_frames_page.child_frame_text()
    expected_child_frame_text = iframes_data["child_frame_text"]
    assert child_frame_text == expected_child_frame_text

    left_menu_page.open_frames()
    frames_page = FramesPage()
    assert frames_page.is_opened(), "Frames page is not opened"

    upper_frame_text = frames_page.upper_frame_text()
    lower_frame_text = frames_page.lower_frame_text()
    assert upper_frame_text == lower_frame_text
