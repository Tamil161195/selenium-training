import time
import pytest

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

@pytest.fixture(scope ='module')
def setup():
    driver = webdriver.Chrome(opts)
    driver.get('https://www.saucedemo.com/')
    time.sleep(2)
    yield driver

@pytest.mark.dependency()
def test_login(setup):
    driver = setup
    wait_obj = WebDriverWait(driver, 5)
    driver.find_element("id","user-name").send_keys('standard_user')
    time.sleep(2)

    driver.find_element('id',"password").send_keys('secret_sauceeeee')
    time.sleep(2)

    driver.find_element('id', 'login-button').click()
    time.sleep(3)
    wait_obj.until(expected_conditions.url_contains('inventory'))


@pytest.mark.dependency(depends=['test_login'])         
def test_logout(setup):
    driver = setup
    driver.find_element('xpath', '//button[@id="react-burger-menu-btn"]').click()
    time.sleep(2)
    driver.find_element('xpath', '//a[text()="Logout"]').click()
