from unittest.mock import MagicMock

import pytest

from services.interfaces import BaseAlarmService, BaseAlarmServiceFactory


def test_base_alarm_service_cannot_be_instantiated() -> None:
    """Запрещает прямое создание абстрактного сервиса будильника."""
    with pytest.raises(TypeError):
        BaseAlarmService()


def test_base_alarm_service_factory_cannot_be_instantiated() -> None:
    """Запрещает прямое создание абстрактной фабрики сервиса."""
    with pytest.raises(TypeError):
        BaseAlarmServiceFactory()


def test_abstract_methods_have_default_empty_bodies() -> None:
    """Сохраняет пустые тела абстрактных методов по умолчанию."""
    assert BaseAlarmService.wake_up_app(MagicMock()) is None
    assert BaseAlarmServiceFactory.create(MagicMock(), MagicMock(), MagicMock()) is None
