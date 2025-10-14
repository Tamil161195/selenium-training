import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)

driver = webdriver.Chrome(opts)


driver.get('https://in.tradingview.com/')
time.sleep(2)


driver.find_element('xpath', '//span[text()="Search"]').click()
time.sleep(2)


driver.find_element('xpath','//input[@name="query"]').send_keys('Tatamotors')
time.sleep(2)


driver.find_element('xpath','(//button[@aria-label="Search"])[3]').click()
time.sleep(2)

































