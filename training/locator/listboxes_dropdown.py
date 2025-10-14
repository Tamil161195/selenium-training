import time 

#from selenium import webdriver
#from selenium.webdriver.support.select import Select
#opts = webdriver.ChromeOptions()
#opts.add_experimental_option

#driver = webdriver.Chrome(opts)
#driver.get(r'C:\Users\UDHAYA NILA.S\Desktop\selenium_training\training\locator\files\demo.html')
#time.sleep(2)

#list_box = driver.find_element('xpath','//select[@id="standard_cars"]')
#select_obj = Select(list_box)


#select_obj.select_by_index(4)
#time.sleep(2)

#select_obj.select_by_index(7)
#time.sleep(2)

#select_obj.select_by_index(8)
#time.sleep(1)

##select_by_value

#select_obj.select_by_value("aud")
#time.sleep(2)

#select_obj.select_by_value("bmw")
#time.sleep(2)

#select_obj.select_by_value("jgr")
#time.sleep(2)


##select_by_visible_text

#select_obj.select_by_visible_text('Honda')
#time.sleep(2)

#select_obj.select_by_visible_text('Jaguar')
#time.sleep(2)

## multiple_listbox


#from selenium import webdriver

#from selenium.webdriver.support.select import Select

#opts = webdriver.ChromeOptions()
#opts.add_experimental_option("detach", True)

#driver = webdriver.Chrome(opts)

#driver.get(r'C:\Users\UDHAYA NILA.S\Desktop\selenium_training\training\locator\files\demo.html')
#time.sleep(2)

#multiple_list = driver.find_element('xpath','//select[@id="multiple_cars"]')
#select_obj = Select(multiple_list)

## select_b_index

#select_obj.select_by_index(3)
#time.sleep(2)

#select_obj.select_by_index(5)
#time.sleep(2)

#select_obj.select_by_index(6)
#time.sleep(1)

##select_by_value

#select_obj.select_by_value("for")
#time.sleep(2)

#select_obj.select_by_value("min")
#time.sleep(2)

#select_obj.select_by_value("toy")
#time.sleep(1)

##select_by_visible_text

#select_obj.select_by_visible_text('Jaguar')
#time.sleep(2)

#select_obj.select_by_visible_text('Nissan')
#time.sleep(2)

#select_obj.select_by_visible_text('Land Rover')
#time.sleep(2)

#########################################################################################################
##Non standard listbox

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get('https://www.irctc.co.in/nget/train-search')
time.sleep(2)