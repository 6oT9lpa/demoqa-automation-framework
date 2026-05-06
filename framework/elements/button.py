from framework.elements.base_element import BaseElement
from framework.core.log_messages import InfoMessages
from framework.core.logger import get_logger

logger = get_logger(__name__)


class Button(BaseElement):
    def click(self) -> None:
        super().click()