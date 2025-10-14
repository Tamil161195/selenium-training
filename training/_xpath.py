import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)

driver = webdriver.Chrome(opts)


driver.get('https://www.instagram.com/')
time.sleep(2)

driver.find_element('xpath','//input[@aria-label="Phone number, username, or email"]' ).send_keys('9894045940')
time.sleep(1)


driver.find_element('xpath','//input[@type="password"]').send_keys('tamil95')
time.sleep(1)

driver.find_element('xpath', '//div[@class="html-div xdj266r x14z9mp xat24cr x1lziwak xexx8yu xyri2b x18d9i69 x1c1uobl x9f619 xjbqb8w x78zum5 x15mokao x1ga7v0g x16uus16 xbiv7yw x1n2onr6 x1plvlek xryxfnj x1c4vz4f x2lah0s xdt5ytf xqjyukv x1qjc9v5 x1oa3qoh x1nhvcw1"]').click()