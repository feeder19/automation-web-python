# tests/test_login_mobile.py
import pytest
from pages.mobile.login_mobile import LoginPageMobile

@pytest.mark.android
def test_login_mobile(driver):
    page = LoginPageMobile(driver)
    page.login("it.qa@edot.id", "it.QA2025")
    assert True  # Example assertion — replace with element check
