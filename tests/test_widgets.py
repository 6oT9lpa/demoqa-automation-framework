import random

from framework.core import Browser, ConfigManager, TestDataManager as TestData
from framework.pages.left_menu_page import LeftMenuPage
from framework.pages.progress_bar_page import ProgressBarPage
from framework.pages.slider_page import SliderPage
from framework.pages.main_page import MainPage


def test_widgets(browser) -> None:
    widgets_data = TestData().get("widgets")
    base_url = ConfigManager().config.base_url

    Browser().open(base_url)
    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened"

    main_page.open_widgets()
    left_menu_page = LeftMenuPage()
    assert left_menu_page.is_opened(), "Widgets page is not opened"

    left_menu_page.open_slider()
    slider_page = SliderPage()
    assert slider_page.is_opened(), "Slider page is not opened"

    target_slider_value = random.randint(slider_page.min_value(), slider_page.max_value())
    if target_slider_value == slider_page.current_value():
        target_slider_value = slider_page.max_value() if target_slider_value == slider_page.min_value() else target_slider_value - 1

    slider_page.move_slider_to_value(target_slider_value)

    actual_slider_value = slider_page.current_value()
    assert actual_slider_value == target_slider_value

    left_menu_page.open_progress_bar()
    progress_bar_page = ProgressBarPage()
    assert progress_bar_page.is_opened(), "Progress Bar page is not opened"

    target_progress_value = widgets_data["progress_bar_value"]
    tolerance = widgets_data.get("progress_bar_tolerance", 2)

    actual_progress_value = progress_bar_page.stop_when_value_reaches(target_progress_value)
    difference = abs(actual_progress_value - target_progress_value)
    assert difference <= tolerance
