import time


from selenium import webdriver

opts =webdriver.ChromeOptions()
opts.add_experimental_option("detach" , True)

driver = webdriver.Chrome(opts)

driver.get('https://www.facebook.com/')
time.sleep(2)

driver.find_element( 'class name', 'inputtext._55r1._6luy').send_keys('tamil')