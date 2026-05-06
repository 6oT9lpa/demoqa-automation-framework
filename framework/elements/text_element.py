from framework.elements.base_element import BaseElement
from framework.core.log_messages import InfoMessages
from framework.core.logger import get_logger
from framework.utils.text_utils import TextUtils

logger = get_logger(__name__)


class TextElement(BaseElement):
    def normalized_text(self) -> str:
        text = TextUtils.normalize(self.text())
        logger.info(InfoMessages.ELEMENT_NORMALIZED_TEXT.format(name=self.name, locator=self.locator, text=text))
        return text
