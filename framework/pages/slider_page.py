from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

from framework.elements import ElementFactory
from framework.core.log_messages import InfoMessages
from framework.core.logger import get_logger
from framework.pages.base_page import BasePage
from framework.utils.waiter import Waiter

logger = get_logger(__name__)


class SliderPage(BasePage):
    header = ElementFactory.text(
        (By.XPATH, "//*[@id='sliderContainer'] | //h1[normalize-space()='Slider']"),
        "Slider page header",
    )
    slider = ElementFactory.input((By.ID, "slider"), "Slider range input")
    slider_value = ElementFactory.input((By.ID, "sliderValue"), "Slider value input")

    @property
    def unique_element(self):
        return self.slider

    def current_value(self) -> int:
        return int(self.slider_value.get_attribute("value"))

    def min_value(self) -> int:
        return int(self.slider.get_attribute("min"))

    def max_value(self) -> int:
        return int(self.slider.get_attribute("max"))

    def move_slider_to_value(self, target_value: int) -> None:
        slider = self.slider.find_element()
        min_value = self.min_value()
        max_value = self.max_value()
        target_value = max(min_value, min(target_value, max_value))
        current_value = int(slider.get_attribute("value"))
        logger.info(
            InfoMessages.SLIDER_MOVE.format(
                target=target_value,
                min_value=min_value,
                max_value=max_value,
                current=current_value,
            )
        )

        width = slider.size["width"]
        current_x = self._value_to_centered_offset(current_value, min_value, max_value, width)
        target_x = self._value_to_centered_offset(target_value, min_value, max_value, width)

        ActionChains(self.driver).move_to_element_with_offset(slider, current_x, 0).click_and_hold().move_by_offset(
            target_x - current_x,
            0,
        ).release().perform()

        self._adjust_slider_with_keyboard(target_value)
        logger.info(InfoMessages.SLIDER_MOVED.format(target=target_value, actual=self.current_value()))

    def _adjust_slider_with_keyboard(self, target_value: int) -> None:
        slider = self.slider.find_element()
        slider.click()

        current_value = self._current_value()
        while current_value != target_value:
            key = Keys.ARROW_RIGHT if current_value < target_value else Keys.ARROW_LEFT
            slider.send_keys(key)
            current_value = self._current_value()

    @staticmethod
    def _value_to_centered_offset(value: int, min_value: int, max_value: int, width: int) -> int:
        value_ratio = (value - min_value) / (max_value - min_value)
        return round(value_ratio * width - width / 2)

    def _current_value(self) -> int:
        return int(Waiter.present(self.slider_value.locator).get_attribute("value"))
