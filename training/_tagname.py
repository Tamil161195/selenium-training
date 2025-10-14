#tag name eg1


import time


from selenium import webdriver

opts= webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)


driver.get('https://www.instagram.com/')
time.sleep(2)


driver.find_element('tag name',  'input' ).send_keys('Tamil')
time.sleep(1)

driver.find_element('tag name',  'input').send_keys('tamil95@')


###############################################






























##eg2 tag name

import time

from selenium import webdriver

opts= webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)

driver = webdriver.Chrome(opts)


driver.get('https://www.facebook.com/')
time.sleep(2)



driver.find_element('tag name', 'input').send_keys('tamil')
time.sleep(3)


driver.find_element('tag name', 'input').send_keys('1995')