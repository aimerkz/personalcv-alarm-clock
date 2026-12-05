import pytest

from config.settings import Settings


def test_defaults(clean_env: pytest.MonkeyPatch) -> None:
    """Возвращает значения настроек по умолчанию, если переменные окружения не заданы."""
    settings = Settings(_env_file=None)

    assert settings.PAGE_LOAD_TIMEOUT == 20
    assert settings.BUTTON_CLICK_TIMEOUT == 10
    assert settings.SWITCH_TO_IFRAME_TIMEOUT == 15
    assert settings.APP_URL == "https://amerkulovcv.streamlit.app"


def test_environment_variables_override_defaults(
    clean_env: pytest.MonkeyPatch,
) -> None:
    """Переопределяет настройки по умолчанию через переменные окружения."""
    clean_env.setenv("PAGE_LOAD_TIMEOUT", "5")
    clean_env.setenv("BUTTON_CLICK_TIMEOUT", "6")
    clean_env.setenv("SWITCH_TO_IFRAME_TIMEOUT", "7")
    clean_env.setenv("APP_URL", "https://example.com")

    settings = Settings(_env_file=None)

    assert settings.PAGE_LOAD_TIMEOUT == 5
    assert settings.BUTTON_CLICK_TIMEOUT == 6
    assert settings.SWITCH_TO_IFRAME_TIMEOUT == 7
    assert settings.APP_URL == "https://example.com"


def test_init_arguments_take_precedence_over_environment(
    clean_env: pytest.MonkeyPatch,
) -> None:
    """Отдаёт приоритет аргументам инициализации над переменными окружения."""
    clean_env.setenv("APP_URL", "https://env.example.com")

    settings = Settings(_env_file=None, APP_URL="https://init.example.com")

    assert settings.APP_URL == "https://init.example.com"
