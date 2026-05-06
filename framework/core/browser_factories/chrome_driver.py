from selenium import webdriver
from selenium.webdriver import ChromeOptions
from selenium.webdriver.remote.webdriver import WebDriver

from framework.core.browser_factories.driver import DriverFactory
from framework.models.config import Config
from framework.utils.download_utils import DownloadUtils


class ChromeDriverFactory(DriverFactory):
    INCOGNITO_ARGUMENT = "--incognito"

    def create(self, config: Config) -> WebDriver:
        options = ChromeOptions()
        options.add_experimental_option(
            "prefs",
            {
                "download.default_directory": str(DownloadUtils.directory()),
                "download.prompt_for_download": False,
                "download.directory_upgrade": True,
                "safebrowsing.enabled": True,
            },
        )
        if config.incognito:
            options.add_argument(self.INCOGNITO_ARGUMENT)
        self._add_browser_arguments(options, config)
        driver = webdriver.Chrome(options=options)
        driver.execute_cdp_cmd(
            "Page.setDownloadBehavior",
            {
                "behavior": "allow",
                "downloadPath": str(DownloadUtils.directory()),
            },
        )
        return driver
