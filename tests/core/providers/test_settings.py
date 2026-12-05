from dishka import make_container

from config.settings import Settings
from core.providers.settings import SettingsProvider


def test_settings_provider_resolves_settings_from_context(
    settings: Settings,
) -> None:
    """Получает настройки, переданные через контекст dishka."""
    container = make_container(
        SettingsProvider(),
        context={Settings: settings},
    )

    with container() as request_container:
        assert request_container.get(Settings) is settings
