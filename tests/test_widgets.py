import random

from framework.core import Browser, ConfigManager, TestDataManager as TestData
from framework.pages.left_menu_page import LeftMenuPage
from framework.pages.progress_bar_page import ProgressBarPage
from framework.pages.slider_page import SliderPage
from framework.pages.main_page import MainPage
from tests.utils import LogClass, log


def test_widgets(browser) -> None:
    widgets_data = TestData().get("widgets")
    base_url = ConfigManager().config.base_url

    log(LogClass.INFO, "Test started: Widgets")
    log(LogClass.INFO, f"Opening main page: url={base_url}")
    Browser().open(base_url)
    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened"
    log(LogClass.INFO, "Main page is opened")

    log(LogClass.INFO, "Widgets section")
    main_page.open_widgets()
    left_menu_page = LeftMenuPage()
    assert left_menu_page.is_opened(), "Widgets page is not opened"
    log(LogClass.INFO, "Widgets section is opened")

    log(LogClass.INFO, "Opening Slider page from left menu")
    left_menu_page.open_slider()
    slider_page = SliderPage()
    assert slider_page.is_opened(), "Slider page is not opened"
    log(LogClass.INFO, "Slider page is opened")

    target_slider_value = random.randint(slider_page.min_value(), slider_page.max_value())
    if target_slider_value == slider_page.current_value():
        target_slider_value = slider_page.max_value() if target_slider_value == slider_page.min_value() else target_slider_value - 1

    log(LogClass.INFO, f"Moving slider like a user: target_value={target_slider_value}")
    slider_page.move_slider_to_value(target_slider_value)

    actual_slider_value = slider_page.current_value()
    log(LogClass.INFO, f"Slider value: actual={actual_slider_value}, expected={target_slider_value}")
    assert actual_slider_value == target_slider_value

    log(LogClass.INFO, "Opening Progress Bar page from left menu")
    left_menu_page.open_progress_bar()
    progress_bar_page = ProgressBarPage()
    assert progress_bar_page.is_opened(), "Progress Bar page is not opened"
    log(LogClass.INFO, "Progress Bar page is opened")

    target_progress_value = widgets_data["progress_bar_value"]
    tolerance = widgets_data.get("progress_bar_tolerance", 2)
    log(LogClass.INFO, f"Starting progress bar and stopping near target: target={target_progress_value}, tolerance={tolerance}")

    actual_progress_value = progress_bar_page.stop_when_value_reaches(target_progress_value)
    difference = abs(actual_progress_value - target_progress_value)
    log(
        LogClass.INFO,
        f"Progress bar value after stop: actual={actual_progress_value}, expected={target_progress_value}, "
        f"difference={difference}, tolerance={tolerance}",
    )
    assert difference <= tolerance

    log(LogClass.INFO, "Test finished successfully: Widgets")
