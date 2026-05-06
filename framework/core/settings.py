from framework.utils.json_data_loader import JsonDataLoader
from framework.core.singleton import SingletonMeta
from framework.models.config import Config
from framework.models.test_data import AlertsData, HandlesData, IframesData, TablesData, TestData, WidgetsData


class ConfigManager(metaclass=SingletonMeta):
    CONFIG_FILE_NAME = "config.json"

    def __init__(self) -> None:
        self.config = Config.from_dict(JsonDataLoader().load(self.CONFIG_FILE_NAME))


class TestDataManager(metaclass=SingletonMeta):
    __test__ = False
    TEST_DATA_FILE_NAME = "test_data.json"

    def __init__(self) -> None:
        self.data = TestData.from_dict(JsonDataLoader().load(self.TEST_DATA_FILE_NAME))

    @property
    def alerts(self) -> AlertsData:
        return self.data.alerts

    @property
    def iframes(self) -> IframesData:
        return self.data.iframes

    @property
    def handles(self) -> HandlesData:
        return self.data.handles

    @property
    def tables(self) -> TablesData:
        return self.data.tables

    @property
    def widgets(self) -> WidgetsData:
        return self.data.widgets
