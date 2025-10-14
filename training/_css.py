import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)

driver = webdriver.Chrome(opts)

driver.get('https://www.facebook.com/r.php?entry_point=login')
time.sleep

driver.find_element('css selector', 'input[name="firstname"]').send_keys('Tamil')
time.sleep(2)

driver.find_element('css selector', 'input[name="lastname"]').send_keys('kumaran')
time.sleep(2)

driver.find_element('css selector', 'input[name="reg_email__"]').send_keys('tamil@gmail.com')

#######################################################################################################


















