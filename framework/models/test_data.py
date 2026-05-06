from dataclasses import dataclass


@dataclass(frozen=True)
class AlertsData:
    simple_alert_text: str
    timer_alert_text: str
    confirm_alert_text: str
    confirm_result_text: str
    prompt_alert_text: str
    prompt_result_template: str

    @classmethod
    def from_dict(cls, data: dict) -> "AlertsData":
        return cls(
            simple_alert_text=data["simple_alert_text"],
            timer_alert_text=data["timer_alert_text"],
            confirm_alert_text=data["confirm_alert_text"],
            confirm_result_text=data["confirm_result_text"],
            prompt_alert_text=data["prompt_alert_text"],
            prompt_result_template=data["prompt_result_template"],
        )


@dataclass(frozen=True)
class IframesData:
    parent_frame_text: str
    child_frame_text: str

    @classmethod
    def from_dict(cls, data: dict) -> "IframesData":
        return cls(
            parent_frame_text=data["parent_frame_text"],
            child_frame_text=data["child_frame_text"],
        )


@dataclass(frozen=True)
class HandlesData:
    sample_url_path: str
    sample_page_text: str

    @classmethod
    def from_dict(cls, data: dict) -> "HandlesData":
        return cls(
            sample_url_path=data["sample_url_path"],
            sample_page_text=data["sample_page_text"],
        )


@dataclass(frozen=True)
class UserData:
    first_name: str
    last_name: str
    email: str
    age: str
    salary: str
    department: str

    @classmethod
    def from_dict(cls, data: dict) -> "UserData":
        return cls(
            first_name=data["first_name"],
            last_name=data["last_name"],
            email=data["email"],
            age=str(data["age"]),
            salary=str(data["salary"]),
            department=data["department"],
        )


@dataclass(frozen=True)
class TablesData:
    users: tuple[UserData, ...]

    @classmethod
    def from_dict(cls, data: dict) -> "TablesData":
        return cls(users=tuple(UserData.from_dict(user) for user in data["users"]))


@dataclass(frozen=True)
class WidgetsData:
    progress_bar_value: int

    @classmethod
    def from_dict(cls, data: dict) -> "WidgetsData":
        return cls(
            progress_bar_value=int(data["progress_bar_value"]),
        )


@dataclass(frozen=True)
class TestData:
    alerts: AlertsData
    iframes: IframesData
    handles: HandlesData
    tables: TablesData
    widgets: WidgetsData

    @classmethod
    def from_dict(cls, data: dict) -> "TestData":
        return cls(
            alerts=AlertsData.from_dict(data["alerts"]),
            iframes=IframesData.from_dict(data["iframes"]),
            handles=HandlesData.from_dict(data["handles"]),
            tables=TablesData.from_dict(data["tables"]),
            widgets=WidgetsData.from_dict(data["widgets"]),
        )
