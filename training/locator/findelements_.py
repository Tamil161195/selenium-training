#import time

#from selenium import webdriver

#opts = webdriver.ChromeOptions()
#opts.add_experimental_option('detach', True)

#driver = webdriver.Chrome(opts)

#driver.get(r'C:\Users\UDHAYA NILA.S\Desktop\selenium_training\training\locator\files\demo.html')
#time.sleep(2)


#all_textboxes = driver.find_elements('xpath', '//input[@name="fname"]')


#data_list = ['dark','got','heart beat','wednesday', 'breaking bad', 'suzhal','arrow', 'demon','label']

#for textbox, data in zip(all_textboxes,data_list):
 #   textbox.send_keys(data)
##############################################################################################################





#eg2

#import time


#from selenium import webdriver

#opts = webdriver.ChromeOptions()
#opts.add_experimental_option("detach", True)

#driver = webdriver.Chrome(opts)

#driver.get('https://demowebshop.tricentis.com/')
#time.sleep(2)

#categories = driver.find_elements('xpath','//div[@class="block block-category-navigation"]//a')


#for ele in categories:
#    print(ele.text)
###########################################################################################################











#eg3


#import time


#from selenium import webdriver


#opts = webdriver.ChromeOptions()
#opts.add_experimental_option("detach", True)

#driver = webdriver.Chrome(opts)


#driver.get('https://www.myntra.com/')
#time.sleep(2)

#popular_searches = driver.find_elements('xpath','//div[@data-reactid="139"]/a')

#for ele in popular_searches:
  #  print(ele.text)
#########################################################################################################


#eg4



#import time


#from selenium import webdriver

#opts = webdriver.ChromeOptions()
#opts.add_experimental_option('detach', True)

#driver = webdriver.Chrome(opts)


#driver.get('https://www.python.org/')
#time.sleep(1)


#all_links = driver.find_elements('tagname','a')

#for link in all_links:
#    print(link.get_attribute('href'))
##########################################################################################


import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver = webdriver.Chrome(opts)

driver.get('https://demowebshop.tricentis.com/')
time.sleep(2)

footer_elements = driver.find_elements('xpath','//div[@class="footer-menu-wrapper"]//a')

for ele in footer_elements:
    print(ele.text)