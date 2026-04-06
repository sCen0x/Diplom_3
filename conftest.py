import pytest
from helpers.urls import Urls
from page_objects.login_page import LoginPage
from selenium import webdriver

@pytest.fixture(params=["chrome"])
def driver(request):
    if request.param == "chrome":
        browser = webdriver.Chrome()
    else:
        browser = webdriver.Firefox()
    browser.get(Urls.URL)
    yield browser
    browser.quit()      


@pytest.fixture
def authorized_driver(driver):
    login_page = LoginPage(driver)
    login_page.authorize("maslennikov_36@gmail.com", "qwerty123456")
    return driver
