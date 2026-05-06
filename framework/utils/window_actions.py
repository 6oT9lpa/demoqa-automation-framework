from selenium.webdriver.remote.webdriver import WebDriver

from framework.core.browser import Browser
from framework.core.log_messages import InfoMessages
from framework.core.logger import get_logger
from framework.utils.waiter import Waiter

logger = get_logger(__name__)


class WindowActions:
    @staticmethod
    def driver() -> WebDriver:
        return Browser().driver

    @staticmethod
    def current_handle() -> str:
        handle = WindowActions.driver().current_window_handle
        logger.info(InfoMessages.WINDOW_CURRENT_HANDLE.format(handle=handle))
        return handle

    @staticmethod
    def handles() -> list[str]:
        handles = WindowActions.driver().window_handles
        logger.info(InfoMessages.WINDOW_HANDLES.format(count=len(handles), handles=handles))
        return handles

    @staticmethod
    def switch_to(handle: str) -> None:
        logger.info(InfoMessages.WINDOW_SWITCH.format(handle=handle))
        WindowActions.driver().switch_to.window(handle)
        logger.info(InfoMessages.WINDOW_SWITCHED.format(handle=handle, url=WindowActions.driver().current_url))

    @staticmethod
    def switch_to_new_window(old_handles: list[str], timeout: int | None = None) -> str:
        old_handles_set = set(old_handles)
        logger.info(InfoMessages.WINDOW_WAIT_NEW.format(old_handles=old_handles, timeout=timeout))

        def _new_window_is_opened(driver: WebDriver) -> str | bool:
            for handle in driver.window_handles:
                if handle not in old_handles_set:
                    driver.switch_to.window(handle)
                    return handle
            return False

        handle = Waiter.until(_new_window_is_opened, timeout)
        logger.info(InfoMessages.WINDOW_NEW_OPENED.format(handle=handle, handles=WindowActions.driver().window_handles))
        return handle

    @staticmethod
    def close_current_and_switch_to(handle: str) -> None:
        logger.info(InfoMessages.WINDOW_CLOSE_CURRENT.format(handle=handle))
        WindowActions.driver().close()
        WindowActions.switch_to(handle)
