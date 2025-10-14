#import time
## ##Intialize the Chrome browser
# from selenium import webdriver
# c_driver=webdriver.Chrome()
# time.sleep(30)




from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
c_driver = webdriver.Chrome(opts)



