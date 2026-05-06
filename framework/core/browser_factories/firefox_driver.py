from selenium import webdriver
from selenium.webdriver import FirefoxOptions
from selenium.webdriver.remote.webdriver import WebDriver

from framework.core.browser_factories.driver import DriverFactory
from framework.models.config import Config
from framework.utils.download_utils import DownloadUtils


class FirefoxDriverFactory(DriverFactory):
    INCOGNITO_ARGUMENT = "-private"
    DOWNLOAD_MIME_TYPES = ",".join(
        (
            "application/octet-stream",
            "application/pdf",
            "image/jpeg",
            "image/png",
            "text/plain",
        )
    )

    def create(self, config: Config) -> WebDriver:
        options = FirefoxOptions()
        options.set_preference("browser.download.folderList", 2)
        options.set_preference("browser.download.dir", str(DownloadUtils.directory()))
        options.set_preference("browser.download.useDownloadDir", True)
        options.set_preference("browser.download.alwaysOpenPanel", False)
        options.set_preference("browser.helperApps.neverAsk.saveToDisk", self.DOWNLOAD_MIME_TYPES)
        options.set_preference("pdfjs.disabled", True)
        if config.incognito:
            options.add_argument(self.INCOGNITO_ARGUMENT)
        self._add_browser_arguments(options, config)
        return webdriver.Firefox(options=options)
