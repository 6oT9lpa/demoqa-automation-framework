import shutil
import time
from pathlib import Path

from framework.core import Browser, ConfigManager
from framework.pages.left_menu_page import LeftMenuPage
from framework.pages.main_page import MainPage
from framework.pages.upload_download_page import UploadDownloadPage
from tests.utils import LogClass, log


def test_uploading_and_downloading(browser) -> None:
    base_url = ConfigManager().config.base_url
    download_dir = Path(__file__).resolve().parents[1] / "downloads"
    _prepare_download_dir(download_dir)
    _allow_downloads_to(download_dir)

    log(LogClass.INFO, "Test started: Files. Uploading and downloading")
    log(LogClass.INFO, f"Opening main page: url={base_url}")
    Browser().open(base_url)
    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened"
    log(LogClass.INFO, "Main page is opened")

    log(LogClass.INFO, "Opening Elements section")
    main_page.open_elements()
    left_menu_page = LeftMenuPage()
    assert left_menu_page.is_opened(), "Elements page is not opened"
    log(LogClass.INFO, "Elements section is opened")

    log(LogClass.INFO, "Opening Upload and Download page from left menu")
    left_menu_page.open_upload_and_download()
    upload_download_page = UploadDownloadPage()
    assert upload_download_page.is_opened(), "Upload and Download page is not opened"
    log(LogClass.INFO, "Upload and Download page is opened")

    expected_file_name = upload_download_page.downloaded_file_name()
    expected_file_path = download_dir / expected_file_name
    log(LogClass.INFO, f"Downloading file: expected_path='{expected_file_path}'")
    upload_download_page.download_file()

    downloaded_file = _wait_for_downloaded_file(expected_file_path)
    log(LogClass.INFO, f"File downloaded successfully: path='{downloaded_file}', size={downloaded_file.stat().st_size}")
    assert downloaded_file.exists()
    assert downloaded_file.stat().st_size > 0

    log(LogClass.INFO, f"Uploading downloaded file: path='{downloaded_file}'")
    upload_download_page.upload_file(downloaded_file)

    uploaded_path_text = upload_download_page.uploaded_path_text()
    log(LogClass.INFO, f"Uploaded file path text: actual='{uploaded_path_text}', expected_file_name='{downloaded_file.name}'")
    assert downloaded_file.name in uploaded_path_text

    log(LogClass.INFO, "Test finished successfully: Files. Uploading and downloading")


def _allow_downloads_to(download_dir: Path) -> None:
    Browser().driver.execute_cdp_cmd(
        "Page.setDownloadBehavior",
        {
            "behavior": "allow",
            "downloadPath": str(download_dir),
        },
    )


def _prepare_download_dir(download_dir: Path) -> None:
    if download_dir.exists():
        shutil.rmtree(download_dir)
    download_dir.mkdir(parents=True)


def _wait_for_downloaded_file(file_path: Path, timeout: int = 10) -> Path:
    deadline = time.monotonic() + timeout
    temporary_file_path = Path(f"{file_path}.crdownload")

    while time.monotonic() < deadline:
        if file_path.exists() and not temporary_file_path.exists():
            return file_path
        time.sleep(0.1)

    raise AssertionError(f"Downloaded file was not found: {file_path}")
