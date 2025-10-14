import time

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions


opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)

driver = webdriver.Chrome(opts)

wait_obj = WebDriverWait(driver, 30)

driver.get(r'C:\Users\UDHAYA NILA.S\Desktop\selenium_training\training\locator\files\loading.html')


wait_obj.until(expected_conditions.visibility_of_element_located(('xpath','//div[contains(text(),"FirstName")]')))

driver.find_element('xpath', '//input[@name="fname"]').send_keys('tamil')

driver.find_element('xpath', '//input[@name="lname"]').send_keys('kumaran')


