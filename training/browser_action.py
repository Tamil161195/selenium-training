##
import time

from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)

driver=webdriver.Chrome(opts)


driver.get('https://www.myntra.com/')
time.sleep(2)

driver.maximize_window()
time.sleep(2)

driver.minimize_window()

driver.back()
time.sleep(2)


driver.forward()
time.sleep(2)

driver.refresh()
time.sleep(2)

driver.fullscreen_window()
time.sleep(2)

print(driver.current_url)
print(driver.title)
print(driver.name)


driver.save_screenshot('myntra_ss.png')
driver.save_screenshot(r"C:\Users\UDHAYA NILA.S\Desktop\selenium_training\training\myn_ss.png")