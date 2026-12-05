import pytest

ENV_NAMES = (
    "PAGE_LOAD_TIMEOUT",
    "BUTTON_CLICK_TIMEOUT",
    "SWITCH_TO_IFRAME_TIMEOUT",
    "APP_URL",
)


@pytest.fixture
def clean_env(monkeypatch: pytest.MonkeyPatch) -> pytest.MonkeyPatch:
    """Удаляет переменные окружения, влияющие на настройки."""
    for name in ENV_NAMES:
        monkeypatch.delenv(name, raising=False)
    return monkeypatch
