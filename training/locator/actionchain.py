import time

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)

driver = webdriver.Chrome(opts)

ac_obj = ActionChains(driver)


#driver.get('https://www.myntra.com/')
#time.sleep(2)


#men = driver.find_element('xpath','(//a[text()="Men"])[1]')
#ac_obj.move_to_element(men).perform()
#time.sleep(2)

#kids = driver.find_element('xpath','//a[text()="Kids"]')
#ac_obj.move_to_element(kids).perform()
#########################################################################################

#driver.get('https://testautomationpractice.blogspot.com/')
#time.sleep(2)

#ele1 = driver.find_element('xpath', '//button[text()="Copy Text"]')
#ac_obj.double_click(ele1).perform()
#time.sleep(2)
#############################################################################################

#right click element

#driver.get('https://testautomationpractice.blogspot.com/')
#time.sleep(2)

#ac_obj.context_click().perform()
#time.sleep(2)

#ele = driver.find_element('xpath', '//h2[text()="Dynamic Button"]')
#ac_obj.context_click(ele).perform()
##################################################################################################

#scrolling operation


#driver.get('https://www.myntra.com/')
#time.sleep(2)


#ele = driver.find_element('xpath', '//a[text()=" ONLINE SHOPPING "]')
#ac_obj.scroll_to_element(ele).perform()

####################################################################################################

#page down scrolling

#driver.get('https://www.myntra.com/')
#time.sleep(2)

#ac_obj.send_keys(Keys.PAGE_DOWN).perform()
#time.sleep(2)

#ac_obj.send_keys(Keys.PAGE_DOWN).perform()
#time.sleep(2)

#ac_obj.send_keys(Keys.PAGE_DOWN).perform()
#time.sleep(2)


#ac_obj.send_keys(Keys.PAGE_UP).perform()
#time.sleep(2)

#ac_obj.send_keys(Keys.PAGE_UP).perform()
#time.sleep(2)

#################################################################################################

# drag and drop

#driver.get('https://testautomationpractice.blogspot.com/')
#time.sleep(2)

#ele = driver.find_element('xpath','//h2[text()="SVG Elements"]')
#ac_obj.scroll_to_element(ele).perform()
#time.sleep(2)

#draggable_ele = driver.find_element('xpath','//div[@id="draggable"]')
#droppable_ele = driver.find_element('xpath','//div[@id="droppable"]')

#ac_obj.drag_and_drop(draggable_ele,droppable_ele).perform()
###########################################################################################################

driver.get('https://www.facebook.com/r.php?entry_point=login')
time.sleep(2)

driver.find_element('xpath','//input[@name="firstname"]').send_keys('tamil')
time.sleep(1)


ac_obj.send_keys(Keys.TAB).perform()