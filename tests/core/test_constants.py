from core import constants


def test_constants_values() -> None:
    """Содержит ожидаемые локаторы Selenium, используемые сервисом."""
    assert constants.IFRAME == "iframe"
    assert constants.XPATH == '//button[normalize-space()="Yes, get this app back up!"]'
    assert constants.ELEM_ID == "artem-merkulov"
