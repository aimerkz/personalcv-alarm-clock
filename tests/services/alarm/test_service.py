from unittest.mock import MagicMock, call

from pytest_mock import MockerFixture
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from core import constants
from services.alarm.service import AlarmService


def test_wake_up_app_opens_url_and_runs_steps(
    mocker: MockerFixture, service: AlarmService, driver: MagicMock
) -> None:
    """Открывает URL приложения и запускает проверки кнопки и контента."""
    check_button = mocker.patch.object(service, "_check_and_click_button")
    verify_content = mocker.patch.object(service, "_verify_content_loaded")

    service.wake_up_app()

    driver.get.assert_called_once_with(service.settings.APP_URL)
    check_button.assert_called_once_with()
    verify_content.assert_called_once_with()


def test_check_and_click_button_clicks_found_button(
    mocker: MockerFixture, service: AlarmService, driver: MagicMock
) -> None:
    """Нажимает кнопку пробуждения, когда она становится кликабельной."""
    button = MagicMock()
    predicate = object()
    wait = mocker.patch("services.alarm.service.WebDriverWait")
    wait.return_value.until.return_value = button
    clickable = mocker.patch(
        "services.alarm.service.ec.element_to_be_clickable", return_value=predicate
    )

    service._check_and_click_button()

    wait.assert_called_once_with(driver, service.settings.BUTTON_CLICK_TIMEOUT)
    clickable.assert_called_once_with((By.XPATH, constants.XPATH))
    wait.return_value.until.assert_called_once_with(predicate)
    button.click.assert_called_once_with()


def test_check_and_click_button_does_nothing_when_button_is_missing(
    mocker: MockerFixture, service: AlarmService
) -> None:
    """Ничего не делает, если кнопка пробуждения отсутствует."""
    wait = mocker.patch("services.alarm.service.WebDriverWait")
    wait.return_value.until.return_value = None
    mocker.patch("services.alarm.service.ec.element_to_be_clickable")

    service._check_and_click_button()

    wait.return_value.until.assert_called_once()


def test_check_and_click_button_suppresses_timeout(
    mocker: MockerFixture, service: AlarmService
) -> None:
    """Игнорирует таймаут ожидания кнопки пробуждения."""
    wait = mocker.patch("services.alarm.service.WebDriverWait")
    wait.return_value.until.side_effect = TimeoutException()

    service._check_and_click_button()


def test_verify_content_loaded_switches_to_iframe_and_waits_for_element(
    mocker: MockerFixture, service: AlarmService, driver: MagicMock
) -> None:
    """Переключается на iframe приложения и ожидает появления элемента контента."""
    iframe = MagicMock()
    wait = mocker.patch("services.alarm.service.WebDriverWait")
    wait.return_value.until.side_effect = [iframe, MagicMock()]
    presence = mocker.patch("services.alarm.service.ec.presence_of_element_located")

    service._verify_content_loaded()

    assert wait.call_args_list == [
        call(driver, service.settings.SWITCH_TO_IFRAME_TIMEOUT),
        call(driver, service.settings.PAGE_LOAD_TIMEOUT),
    ]
    driver.switch_to.frame.assert_called_once_with(iframe)
    assert presence.call_args_list == [
        call((By.TAG_NAME, constants.IFRAME)),
        call((By.ID, constants.ELEM_ID)),
    ]


def test_verify_content_loaded_suppresses_timeout_waiting_for_iframe(
    mocker: MockerFixture, service: AlarmService, driver: MagicMock
) -> None:
    """Игнорирует таймаут ожидания iframe приложения."""
    wait = mocker.patch("services.alarm.service.WebDriverWait")
    wait.return_value.until.side_effect = TimeoutException()

    service._verify_content_loaded()

    driver.switch_to.frame.assert_not_called()


def test_verify_content_loaded_suppresses_timeout_waiting_for_element(
    mocker: MockerFixture, service: AlarmService, driver: MagicMock
) -> None:
    """Игнорирует таймаут ожидания элемента контента."""
    iframe = MagicMock()
    wait = mocker.patch("services.alarm.service.WebDriverWait")
    wait.return_value.until.side_effect = [iframe, TimeoutException()]

    service._verify_content_loaded()

    driver.switch_to.frame.assert_called_once_with(iframe)
