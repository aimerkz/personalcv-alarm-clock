from unittest.mock import MagicMock

import pytest

from config.settings import Settings
from services.alarm.service import AlarmService


@pytest.fixture
def service(driver: MagicMock, settings: Settings) -> AlarmService:
    """Создаёт сервис будильника с мок-драйвером и настройками."""
    return AlarmService(driver, settings)
