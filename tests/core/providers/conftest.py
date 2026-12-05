import pytest

from core.providers.webdriver import WebDriverProvider


@pytest.fixture
def provider() -> WebDriverProvider:
    """Создаёт провайдер WebDriver для тестов."""
    return WebDriverProvider()
