import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach',True)

driver = webdriver.Chrome(opts)

driver.get('https://demowebshop.tricentis.com/')
time.sleep(2)

class TestRegister:

    def test_reg_link(self):
        driver.find_element('xpath','//a[text()="Register"]').click()
        time.sleep(2)

    def test_gender_btn(self):
        driver.find_element('xpath','//input[@id="gender-male"]').click()
        time.sleep(2)

    def test_fname(self):
        driver.find_element('xpath','//input[@id="FirstName"]').send_keys('tam')
        time.sleep(2)


    def test_lname(self):
        driver.find_element('xpath','//input[@id="LastName"]').send_keys('kumar')
        time.sleep(2)

    def test_reg_mail(self):
        driver.find_element('xpath','//input[@name="Email"]').send_keys('tamil@gmail.com')
        time.sleep(2)

    def test_reg_pass(self):
        driver.find_element('xpath','//input[@id="Password"]').send_keys('kumaran95')
        time.sleep(2)

    def test_reg_conpass(self):
        driver.find_element('xpath','//input[@id="ConfirmPassword"]').send_keys('kumaran95')
        time.sleep(2)

class TestLogin:

    def test_login_link(self):
        driver.find_element('xpath','//a[text()="Log in"]').click()
        time.sleep(2)

    def test_login_email(self):
        driver.find_element('xpath','//input[@class="email"]').send_keys('udhaya@gmail.com')
        time.sleep(2)

    def test_login_pass(self):
        driver.find_element('xpath','//input[@type="password"]').send_keys('kumaran95')
        time.sleep(2)