import sys
from unittest.mock import MagicMock

import pytest
from pytest_mock import MockerFixture
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from core.providers.webdriver import WebDriverProvider


def test_get_options_configures_chrome(
    mocker: MockerFixture, provider: WebDriverProvider
) -> None:
    """Создаёт опции Chrome с headless-режимом и временным профилем."""
    profile_dir = "/tmp/fake-profile"
    mkdtemp = mocker.patch(
        "core.providers.webdriver.tempfile.mkdtemp", return_value=profile_dir
    )

    options = provider.get_options()

    assert isinstance(options, Options)
    assert "--headless" in options.arguments
    assert "--mute-audio" in options.arguments
    assert "--enable-javascript" in options.arguments
    assert "--disable-dev-shm-usage" in options.arguments
    assert "--disable-gpu" in options.arguments
    assert f"--user-data-dir={profile_dir}" in options.arguments
    mkdtemp.assert_called_once_with()


def test_get_service_configures_chrome_service(
    mocker: MockerFixture, provider: WebDriverProvider
) -> None:
    """Создаёт ChromeService с логированием в stdout и автоматически выбранным портом."""
    chrome_service = mocker.patch("core.providers.webdriver.webdriver.ChromeService")

    service = provider.get_service()

    chrome_service.assert_called_once_with(log_output=sys.stdout, port=0)
    assert service is chrome_service.return_value


def test_get_driver_yields_driver_and_closes_it(
    mocker: MockerFixture, provider: WebDriverProvider, driver: MagicMock
) -> None:
    """Возвращает драйвер Chrome и закрывает его после завершения генератора."""
    chrome = mocker.patch(
        "core.providers.webdriver.webdriver.Chrome", return_value=driver
    )
    service = MagicMock(spec=webdriver.ChromeService)
    options = MagicMock(spec=Options)

    generator = provider.get_driver(service, options)

    assert next(generator) is driver
    chrome.assert_called_once_with(service=service, options=options)
    driver.close.assert_not_called()

    with pytest.raises(StopIteration):
        next(generator)

    driver.close.assert_called_once_with()
