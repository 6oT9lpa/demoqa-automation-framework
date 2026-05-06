from pathlib import Path

from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.pages.base_page import BasePage


class UploadDownloadPage(BasePage):
    _DOWNLOAD_BUTTON_LOCATOR = (By.ID, "downloadButton")

    download_button = ElementFactory.button(_DOWNLOAD_BUTTON_LOCATOR, "Download button")
    upload_input = ElementFactory.input((By.ID, "uploadFile"), "Upload file input")
    uploaded_file_path = ElementFactory.text((By.ID, "uploadedFilePath"), "Uploaded file path")

    def __init__(self) -> None:
        super().__init__(self._DOWNLOAD_BUTTON_LOCATOR, "Upload and download page")

    def downloaded_file_name(self) -> str:
        return self.download_button.get_attribute("download")

    def download_file(self) -> None:
        self.download_button.click()

    def upload_file(self, file_path: Path) -> None:
        self.upload_input.type_when_present(str(file_path))

    def uploaded_path_text(self) -> str:
        return self.uploaded_file_path.text()
