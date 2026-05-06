from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from framework.elements import ElementFactory
from framework.core.logger import get_logger
from framework.pages.base_page import BasePage

logger = get_logger(__name__)


class SliderPage(BasePage):
    _SLIDER_LOCATOR = (By.ID, "slider")

    header = ElementFactory.text((By.XPATH, "//*[@id='sliderContainer'] | //h1[normalize-space()='Slider']"), "Slider page header")
    slider = ElementFactory.input(_SLIDER_LOCATOR, "Slider range input")
    slider_value = ElementFactory.input((By.ID, "sliderValue"), "Slider value input")

    def __init__(self) -> None:
        super().__init__(self._SLIDER_LOCATOR, "Slider page")

    def current_value(self, should_log: bool = True) -> int:
        return int(self.slider_value.get_attribute("value", should_log=should_log))

    def min_value(self, should_log: bool = True) -> int:
        return int(self.slider.get_attribute("min", should_log=should_log))

    def max_value(self, should_log: bool = True) -> int:
        return int(self.slider.get_attribute("max", should_log=should_log))

    def move_slider_to_value(self, target_value: int) -> None:
        min_value = self.min_value(should_log=False)
        max_value = self.max_value(should_log=False)
        target_value = max(min_value, min(target_value, max_value))
        current_value = self._slider_value()
        logger.info(
            "Moving slider: target=%s, min=%s, max=%s, current=%s",
            target_value,
            min_value,
            max_value,
            current_value,
        )

        width = self.slider.width(should_log=False)
        current_x = self._value_to_centered_offset(current_value, min_value, max_value, width)
        target_x = self._value_to_centered_offset(target_value, min_value, max_value, width)

        self.slider.drag_by_offset_from_center(current_x, target_x, should_log=False)
        self._adjust_slider_with_keyboard(target_value)
        logger.info("Slider moved: target=%s, actual=%s", target_value, self.current_value(should_log=False))

    def _adjust_slider_with_keyboard(self, target_value: int) -> None:
        self.slider.click_at_center(should_log=False)

        current_value = self._current_value()
        correction_steps = 0
        while current_value != target_value:
            key = Keys.ARROW_RIGHT if current_value < target_value else Keys.ARROW_LEFT
            self.slider.send_keys(key, should_log=False)
            current_value = self._current_value()
            correction_steps += 1

        logger.info(
            "Slider keyboard adjustment completed: target=%s, actual=%s, steps=%s",
            target_value,
            current_value,
            correction_steps,
        )

    @staticmethod
    def _value_to_centered_offset(value: int, min_value: int, max_value: int, width: int) -> int:
        value_ratio = (value - min_value) / (max_value - min_value)
        return round(value_ratio * width - width / 2)

    def _current_value(self) -> int:
        return int(self.slider_value.get_present_attribute("value", should_log=False))

    def _slider_value(self) -> int:
        return int(self.slider.get_present_attribute("value", should_log=False))
