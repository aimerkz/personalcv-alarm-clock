from unittest.mock import MagicMock

import pytest
from selenium import webdriver

from config.settings import Settings


@pytest.fixture
def driver() -> MagicMock:
    """Создаёт мок драйвера Chrome."""
    return MagicMock(spec=webdriver.Chrome)


@pytest.fixture
def settings() -> Settings:
    return Settings(_env_file=None)
