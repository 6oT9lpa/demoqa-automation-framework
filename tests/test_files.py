from framework.core import Browser, ConfigManager
from framework.pages.left_menu_page import LeftMenuPage
from framework.pages.main_page import MainPage
from framework.pages.upload_download_page import UploadDownloadPage
from framework.utils.download_utils import DownloadUtils
from tests.utils import LogClass, log


def test_uploading_and_downloading(browser) -> None:
    base_url = ConfigManager().config.base_url
    download_dir = DownloadUtils.prepare_directory()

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

    downloaded_file = DownloadUtils.wait_for_file(expected_file_path)
    log(LogClass.INFO, f"File downloaded successfully: path='{downloaded_file}', size={downloaded_file.stat().st_size}")
    assert downloaded_file.exists()
    assert downloaded_file.stat().st_size > 0

    log(LogClass.INFO, f"Uploading downloaded file: path='{downloaded_file}'")
    upload_download_page.upload_file(downloaded_file)

    uploaded_path_text = upload_download_page.uploaded_path_text()
    log(LogClass.INFO, f"Uploaded file path text: actual='{uploaded_path_text}', expected_file_name='{downloaded_file.name}'")
    assert downloaded_file.name in uploaded_path_text

    log(LogClass.INFO, "Test finished successfully: Files. Uploading and downloading")
