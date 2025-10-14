import time

#from selenium import webdriver

#opts = webdriver.ChromeOptions()
#opts.add_experimental_option('detach',True)

#driver = webdriver.Chrome(opts)

#driver.get('https://testautomationpractice.blogspot.com/')
#time.sleep(2)

#driver.find_element('xpath','//button[text()="Confirmation Alert"]').click()
#time.sleep(2)


#alert_obj = driver.switch_to.alert
#alert_obj.accept()
#time.sleep


#driver.find_element('xpath','//button[text()="Confirmation Alert"]').click()
#time.sleep(2)
#alert_obj.dismiss()
#################################################################################################




#from selenium import webdriver

#opts = webdriver.ChromeOptions()
#opts.add_experimental_option('detach',True)

#driver = webdriver.Chrome(opts)


#driver.get('https://testautomationpractice.blogspot.com/')
#time.sleep(2)

#driver.find_element('xpath','//button[text()="Simple Alert"]').click()
#time.sleep(2)


#alert_obj = driver.switch_to.alert
#alert_obj.accept()
#time.sleep(2)

#driver.find_element('xpath','//button[text()="Simple Alert"]').click()
#time.sleep(2)
#alert_obj.dismiss()
#########################################################################################################



#prompt alert

#from selenium import webdriver

#opts = webdriver.ChromeOptions()
#opts.add_experimental_option('detach',True)

#driver = webdriver.Chrome(opts)


#driver.get('https://testautomationpractice.blogspot.com/')
#time.sleep(2)

#driver.find_element('xpath','//button[text()="Prompt Alert"]').click()
#time.sleep(2)


#alert_obj = driver.switch_to.alert

#alert_obj.send_keys('tamil')
#alert_obj.accept()
############################################################################################


#aunthetication popup

#from selenium import webdriver

#opts = webdriver.ChromeOptions()
#opts.add_experimental_option("detach", True)

#driver = webdriver.Chrome(opts)

#driver.get('https://admin:admin@urlthe-internet.herokuapp.com/basic_auth')
#time.sleep(2)

###################################################################################################


#from selenium import webdriver

#opts = webdriver.ChromeOptions()
#opts.add_experimental_option("detach", True)

#driver = webdriver.Chrome(opts)

#driver.get('https://testautomationpractice.blogspot.com/')
#time.sleep(2)

#choose_file = driver.find_element('xpath','//input[@type="file"]')
#file_path = r"C:\Users\UDHAYA NILA.S\Desktop\selenium_training"

#choose_file.send_keys(file_path)



#push notification

#from selenium import webdriver

#opts = webdriver.ChromeOptions()
#opts.add_experimental_option("detach", True)
#opts.add_argument('--disable-notifiaction')

#driver = webdriver.Chrome(opts)

#driver.get('https://www.irctc.co.in/nget/train-search')
#time.sleep(2)
#################################################################################################


from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get('https://testautomationpractice.blogspot.com/')
time.sleep(2)

multiple_files = driver.find_element('xpath', '//input[@id="multipleFilesInput"]')
file1 = r'C:\Users\UDHAYA NILA.S\Desktop\selenium_training\training\locator\files\files1.txt'
file2 = r'C:\Users\UDHAYA NILA.S\Desktop\selenium_training\training\locator\files\files2.doc'
file3 = r'C:\Users\UDHAYA NILA.S\Desktop\selenium_training\training\locator\files\file3.txt'


multiple_files.send_keys(f'{file1}\n{file2}\n{file3}')