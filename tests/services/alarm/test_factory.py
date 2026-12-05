from unittest.mock import MagicMock

from config.settings import Settings
from services.alarm.factory import AlarmServiceFactory
from services.alarm.service import AlarmService


def test_create_returns_alarm_service_with_dependencies(
    driver: MagicMock, settings: Settings
) -> None:
    """Создаёт AlarmService с переданными драйвером и настройками."""
    service = AlarmServiceFactory().create(driver, settings)

    assert isinstance(service, AlarmService)
    assert service.driver is driver
    assert service.settings is settings
