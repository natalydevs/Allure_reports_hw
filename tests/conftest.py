import pytest
from selene import browser

@pytest.fixture(autouse=True, scope='function')
def setup_browser():
    browser.config.window_width = 1280
    browser.config.window_height = 1024
    browser.config.timeout = 6
    yield
    browser.quit()