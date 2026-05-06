from selenium.webdriver.common.by import By

from framework.elements import ElementFactory
from framework.core.log_messages import InfoMessages
from framework.core.logger import get_logger
from framework.forms.base_form import BaseForm

logger = get_logger(__name__)


class RegistrationForm(BaseForm):
    title = ElementFactory.text((By.ID, "registration-form-modal"), "Registration form title")
    first_name_input = ElementFactory.input((By.ID, "firstName"), "First name input")
    last_name_input = ElementFactory.input((By.ID, "lastName"), "Last name input")
    email_input = ElementFactory.input((By.ID, "userEmail"), "Email input")
    age_input = ElementFactory.input((By.ID, "age"), "Age input")
    salary_input = ElementFactory.input((By.ID, "salary"), "Salary input")
    department_input = ElementFactory.input((By.ID, "department"), "Department input")
    submit_button = ElementFactory.button((By.ID, "submit"), "Submit registration form button")
    close_button = ElementFactory.button((By.CSS_SELECTOR, ".modal-content .btn-close"), "Close registration form button")

    @property
    def unique_element(self):
        return self.title

    def fill(self, user: dict[str, str]) -> None:
        logger.info(InfoMessages.FORM_FILL.format(form_name=self.__class__.__name__, data=user.get("email", user)))
        self.first_name_input.clear_and_type(user["first_name"])
        self.last_name_input.clear_and_type(user["last_name"])
        self.email_input.clear_and_type(user["email"])
        self.age_input.clear_and_type(str(user["age"]))
        self.salary_input.clear_and_type(str(user["salary"]))
        self.department_input.clear_and_type(user["department"])

    def submit(self) -> None:
        self.submit_button.click()

    def close(self) -> None:
        self.close_button.click()
