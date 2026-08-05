import allure
import pytest
from pages.login_page import LoginPage
from utils.browser_manager import DriverFactory
from utils.screenshot import Screenshot


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:

        driver = item.funcargs.get("setup_browser")

        if driver:
            screenshot_path = Screenshot.capture(driver, item.name)
            allure.attach.file(screenshot_path , name="Failure Screenshot", attachment_type=allure.attachment_type.PNG)


# this the code for the headlessmode when the headless parameters given at the run time

def pytest_addoption(parser):

    parser.addoption("--browser",action="store",default="chrome",help="Browser Name")
    parser.addoption("--headless",action="store",default="false",help="Run browser in headless mode")

@pytest.fixture()
def setup_browser(request):

    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")

    driver = DriverFactory.get_driver(browser, headless)

    # driver.get(Config.BASE_URL)
    # driver.get("https://indeedemo-fyc.watch.indee.tv/")
    yield driver

    driver.quit()

@pytest.fixture
def login_page(setup_browser):

    return LoginPage(setup_browser)

