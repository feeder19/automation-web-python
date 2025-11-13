# conftest.py
import pytest
from core.driver_factory import DriverFactory

def pytest_addoption(parser):
    parser.addoption("--platform", action="store", default="web",
                     help="choose : web or android")

@pytest.fixture(scope="function")
def driver(request):
    platform = request.config.getoption("--platform")
    driver = DriverFactory.create_driver(platform)
    yield driver
    driver.quit()

@pytest.fixture(scope="session")
def testdata():
    return {
        "valid": {
            "email": "it.qa@edot.id", 
            "password": "it.QA2025"},
        "invalid": {
            "email": "bad", 
            "password": "wrong"
            }
    }

def pytest_collection_modifyitems(config, items):
    """Skip irrelevant tests depending on platform."""
    platform = config.getoption("--platform")

    skip_web = pytest.mark.skip(reason="Skipping web tests on Android run")
    skip_android = pytest.mark.skip(reason="Skipping Android tests on Web run")

    for item in items:
        if platform == "android" and "web" in item.keywords:
            item.add_marker(skip_web)
        elif platform == "web" and "android" in item.keywords:
            item.add_marker(skip_android)