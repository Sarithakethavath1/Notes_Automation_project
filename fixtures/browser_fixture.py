import pytest

from selenium import webdriver

from selenium.webdriver.chrome.options import Options



@pytest.fixture(scope="function")

def driver():

    chrome_options = Options()

    chrome_options.add_argument("--start-maximized")

    driver = webdriver.Remote(

        command_executor="http://localhost:4444/wd/hub",

        options=chrome_options

    )

    yield driver

    driver.quit()