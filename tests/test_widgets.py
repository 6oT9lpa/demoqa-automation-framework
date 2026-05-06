import random

from framework.core.browser import Browser
from framework.core.settings import ConfigManager
from framework.core.settings import TestDataManager as TestData

from framework.pages.left_menu_page import LeftMenuPage
from framework.pages.progress_bar_page import ProgressBarPage
from framework.pages.slider_page import SliderPage
from framework.pages.main_page import MainPage


def test_widgets(browser, step) -> None:
    widgets_data = TestData().widgets
    config = ConfigManager().config
    base_url = config.base_url

    step("Open main page")
    Browser().open(base_url)
    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened"

    step("Open Slider form")
    main_page.open_widgets()
    left_menu_page = LeftMenuPage()
    assert left_menu_page.is_opened(), "Widgets page is not opened"

    left_menu_page.open_slider()
    slider_page = SliderPage()
    assert slider_page.is_opened(), "Slider page is not opened"

    min_slider_value = slider_page.min_value()
    max_slider_value = slider_page.max_value()
    current_slider_value = slider_page.current_value()
    target_slider_value = random.randint(min_slider_value, max_slider_value)
    if target_slider_value == current_slider_value:
        target_slider_value = max_slider_value if target_slider_value == min_slider_value else target_slider_value - 1

    slider_page.move_slider_to_value(target_slider_value)

    actual_slider_value = slider_page.current_value(should_log=False)
    assert actual_slider_value == target_slider_value

    step("Open Progress Bar form")
    left_menu_page.open_progress_bar()
    progress_bar_page = ProgressBarPage()
    assert progress_bar_page.is_opened(), "Progress Bar page is not opened"

    target_progress_value = widgets_data.progress_bar_value

    progress_bar_page.stop_when_value_reaches(target_progress_value, timeout=config.explicit_wait)
    assert progress_bar_page.has_value(target_progress_value)
