import runpy
from pathlib import Path
from unittest.mock import MagicMock

from pytest_mock import MockerFixture

import main as main_module
from config.settings import Settings
from services.interfaces import BaseAlarmService


def _make_container(service: MagicMock) -> MagicMock:
    container = MagicMock()
    container.return_value.__enter__.return_value.get.return_value = service
    return container


def test_main_resolves_service_and_wakes_up_app(
    mocker: MockerFixture, settings: Settings
) -> None:
    """Получает сервис будильника из контейнера и пробуждает приложение."""
    service = MagicMock(spec=BaseAlarmService)
    container = _make_container(service)
    make_container = mocker.patch.object(
        main_module, "make_container", return_value=container
    )
    settings_cls = mocker.patch.object(main_module, "Settings", return_value=settings)

    main_module.main()

    _, kwargs = make_container.call_args
    assert kwargs["context"] == {settings_cls: settings}
    container.return_value.__enter__.return_value.get.assert_called_once_with(
        BaseAlarmService
    )
    service.wake_up_app.assert_called_once_with()


def test_script_entrypoint_wakes_up_app(mocker: MockerFixture) -> None:
    """Запускает main.py как скрипт и пробуждает приложение."""
    service = MagicMock(spec=BaseAlarmService)
    container = _make_container(service)
    make_container = mocker.patch("dishka.make_container", return_value=container)
    main_path = Path(__file__).parent.parent / "src" / "main.py"

    runpy.run_path(str(main_path), run_name="__main__")

    make_container.assert_called_once()
    service.wake_up_app.assert_called_once_with()
