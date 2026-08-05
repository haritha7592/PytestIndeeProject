import allure

from pages.login_page import LoginPage


@allure.feature("Login Module")
@allure.story("Valid Login")
@allure.tag("Smoke")
@allure.testcase("TC_Login_001")
@allure.title("Login using valid credentials")
@allure.description("""Verify that the user is able to login successfully using valid credentials.""")
def test_valid_login(setup_browser):
    login_page = LoginPage(setup_browser)
    login_page.load_login_page()
    login_page.enter_pin()
    login_page.submit()
    assert login_page.verify_login_success()