from unittest.mock import MagicMock

from pytest_mock import MockerFixture

from config.settings import Settings
from core.providers.alarm import AlarmProvider
from services.alarm.factory import AlarmServiceFactory
from services.interfaces import BaseAlarmService, BaseAlarmServiceFactory


def test_get_alarm_factory_returns_concrete_factory() -> None:
    """Предоставляет конкретную фабрику сервиса будильника."""
    factory = AlarmProvider().get_alarm_factory()

    assert isinstance(factory, AlarmServiceFactory)


def test_get_alarm_service_delegates_to_factory(
    mocker: MockerFixture, driver: MagicMock, settings: Settings
) -> None:
    """Делегирует создание сервиса будильника фабрике."""
    expected = MagicMock(spec=BaseAlarmService)
    factory = MagicMock(spec=BaseAlarmServiceFactory)
    factory.create.return_value = expected

    service = AlarmProvider().get_alarm_service(driver, factory, settings)

    assert service is expected
    factory.create.assert_called_once_with(driver, settings)
