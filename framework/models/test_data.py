from pydantic import BaseModel, EmailStr, Field, field_validator


class AlertsData(BaseModel):
    simple_alert_text: str
    timer_alert_text: str
    confirm_alert_text: str
    confirm_result_text: str
    prompt_alert_text: str
    prompt_result_template: str


class IframesData(BaseModel):
    parent_frame_text: str
    child_frame_text: str


class HandlesData(BaseModel):
    sample_url_path: str
    sample_page_text: str

    @field_validator("sample_url_path")
    @classmethod
    def validate_url_path(cls, value: str) -> str:
        if not value.startswith("/"):
            raise ValueError("sample_url_path must start with '/'")

        return value


class UserData(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    age: int = Field(gt=0, lt=120)
    salary: int = Field(ge=0)
    department: str


class TablesData(BaseModel):
    users: tuple[UserData, ...]

    @field_validator("users")
    @classmethod
    def validate_users_not_empty(
        cls,
        value: tuple[UserData, ...],
    ) -> tuple[UserData, ...]:
        if not value:
            raise ValueError("users list cannot be empty")

        return value


class WidgetsData(BaseModel):
    progress_bar_value: int = Field(ge=0, le=100)


class TestData(BaseModel):
    alerts: AlertsData
    iframes: IframesData
    handles: HandlesData
    tables: TablesData
    widgets: WidgetsData