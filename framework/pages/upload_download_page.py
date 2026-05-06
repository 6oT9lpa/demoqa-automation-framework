from pathlib import Path

from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.core.log_messages import InfoMessages
from framework.core.logger import get_logger
from framework.pages.base_page import BasePage

logger = get_logger(__name__)


class UploadDownloadPage(BasePage):
    download_button = ElementFactory.button((By.ID, "downloadButton"), "Download button")
    upload_input = ElementFactory.input((By.ID, "uploadFile"), "Upload file input")
    uploaded_file_path = ElementFactory.text((By.ID, "uploadedFilePath"), "Uploaded file path")

    @property
    def unique_element(self):
        return self.download_button

    def downloaded_file_name(self) -> str:
        return self.download_button.get_attribute("download")

    def download_file(self) -> None:
        self.download_button.click()

    def upload_file(self, file_path: Path) -> None:
        logger.info(InfoMessages.INPUT_TYPE.format(name=self.upload_input.name, locator=self.upload_input.locator, text=file_path))
        self.upload_input.find_present_element().send_keys(str(file_path))

    def uploaded_path_text(self) -> str:
        return self.uploaded_file_path.text()
