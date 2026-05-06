from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.core.logger import get_logger
from framework.models import UserData
from framework.pages.base_page import BasePage

logger = get_logger(__name__)


class RegistrationForm(BasePage):
    _TITLE_LOCATOR = (By.ID, "registration-form-modal")

    _title = ElementFactory.text(_TITLE_LOCATOR, "Registration form title")
    _first_name_input = ElementFactory.input((By.ID, "firstName"), "First name input")
    _last_name_input = ElementFactory.input((By.ID, "lastName"), "Last name input")
    _email_input = ElementFactory.input((By.ID, "userEmail"), "Email input")
    _age_input = ElementFactory.input((By.ID, "age"), "Age input")
    _salary_input = ElementFactory.input((By.ID, "salary"), "Salary input")
    _department_input = ElementFactory.input((By.ID, "department"), "Department input")
    _submit_button = ElementFactory.button((By.ID, "submit"), "Submit registration form button")
    _close_button = ElementFactory.button((By.CSS_SELECTOR, ".modal-content .btn-close"), "Close registration form button")

    def __init__(self) -> None:
        super().__init__(self._TITLE_LOCATOR, "Registration form")

    def fill(self, user: UserData) -> None:
        logger.info("Filling form: form='%s', data='%s'", self.__class__.__name__, user.email)
        self._first_name_input.clear_and_type(user.first_name)
        self._last_name_input.clear_and_type(user.last_name)
        self._email_input.clear_and_type(user.email)
        self._age_input.clear_and_type(user.age)
        self._salary_input.clear_and_type(user.salary)
        self._department_input.clear_and_type(user.department)

    def submit(self) -> None:
        self._submit_button.click()

    def close(self) -> None:
        self._close_button.click()
