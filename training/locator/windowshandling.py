import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver = webdriver.Chrome(opts)

driver.get('https://demowebshop.tricentis.com/')
time.sleep(2)

driver.find_element('xpath','//a[text()="Google+"]').click()
time.sleep(2)

handles = driver.window_handles
print(handles)

driver.switch_to.window(handles[1])
time.sleep(2)

driver.find_element('xpath','//input[@name="q"]').send_keys('google pixel 10')
time.sleep(2)

#####################################################################################################


import time

from selenium import webdriver
from selenium

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver = webdriver.Chrome(opts)


driver.get('https://www.myntra.com/')