import pytest
from flows.login_flow import LoginFlow

@pytest.mark.web
def test_valid_login(driver, testdata):
    login_flow = LoginFlow(driver)
    login_flow.perform_login(testdata["valid"]["email"], testdata["valid"]["password"])
    # assert "dashboard" in driver.current_url
