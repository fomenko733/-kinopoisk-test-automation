import pytest


@pytest.mark.ui
def test_check_ui_marker():
    assert True


@pytest.mark.api
def test_check_api_marker():
    assert True
