from framework.core.browser import Browser
from framework.core.settings import ConfigManager

from framework.pages.left_menu_page import LeftMenuPage
from framework.pages.main_page import MainPage
from framework.pages.upload_download_page import UploadDownloadPage
from framework.utils.download import DownloadUtils


def test_uploading_and_downloading(browser, step) -> None:
    base_url = ConfigManager().config.base_url
    download_dir = DownloadUtils.prepare_directory()

    step("Open main page")
    Browser().open(base_url)
    main_page = MainPage()
    assert main_page.is_opened(), "Main page is not opened"

    step("Open Upload and Download form")
    main_page.open_elements()
    left_menu_page = LeftMenuPage()
    assert left_menu_page.is_opened(), "Elements page is not opened"

    left_menu_page.open_upload_and_download()
    upload_download_page = UploadDownloadPage()
    assert upload_download_page.is_opened(), "Upload and Download page is not opened"

    step("Download file")
    expected_file_name = upload_download_page.downloaded_file_name()
    expected_file_path = download_dir / expected_file_name
    upload_download_page.download_file()

    downloaded_file = DownloadUtils.wait_for_file(expected_file_path)
    assert downloaded_file.exists()
    assert downloaded_file.stat().st_size > 0

    step("Upload downloaded file")
    upload_download_page.upload_file(downloaded_file)

    uploaded_path_text = upload_download_page.uploaded_path_text()
    assert downloaded_file.name in uploaded_path_text
