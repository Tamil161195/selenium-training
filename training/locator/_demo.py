import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)

driver = webdriver.Chrome(opts)


driver.get(r'C:\Users\UDHAYA NILA.S\Desktop\selenium_training\training\locator\files\demo.html')
time.sleep(2)

driver.find_element('xpath', '//td[text()="Ruby"]/..//input[@name="download"]').click()
time.sleep(2)


driver.find_element('xpath', '//td[text()="Python"]/..//input[@type="checkbox"]').click()
time.sleep(1)

driver.find_element('xpath', '//td[text()="Android"]/..//a[@target="_blank"]').click()