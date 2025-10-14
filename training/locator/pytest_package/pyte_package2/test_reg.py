import time

class TestRegister:

    def test_reg_link(self, launching_browser):
        launching_browser.find_element('xpath','//a[text()="Register"]').click()

    def test_gen_btn(self, launching_browser):
        launching_browser.find_element('xpath','//input[@id="gender-male"]').click()

    def test_fname(self, launching_browser):
        launching_browser.find_element('id', 'FirstName').send_keys('Ram')

    def test_lname(self, launching_browser):
        launching_browser.find_element('id', 'LastName').send_keys('Sharma')

    def test_reg_email(self, launching_browser):
        launching_browser.find_element('id', 'Email').send_keys('ram@gmail.com')

    def test_reg_pwd(self, launching_browser):
        launching_browser.find_element('id', 'Password').send_keys('ram@12345')

    def test_confirm_pwd(self, launching_browser):
        launching_browser.find_element('id', 'ConfirmPassword').send_keys('ram@12345')
        time.sleep(2)