import pytest

#@pytest.fixture()
#def greet():
#    print("good morning")

#def test_login (greet):
#    print("login executing")

#def test_logout(greet):
#   print("logout executing")    


#@pytest.fixture
#def greet():
#    print("good morning")

#def test_login(greet):
#    print("login executing")

#def test_signup(greet):
#    print("signup executing")

#def test_logout(greet):
#    print("logout ecxecuting")       


#############################################################################################

#@pytest.fixture()
#def greet():
 #   print("good morning")
  #  yield
   # print("good evening")

#def test_login(greet):
 #   print("login executing")

#def test_signup(greet):
 #   print("signup executing")

#def test_logout(greet):
 #   print("logout executing")    

 ######################################################################################################

#@pytest.fixture(scope='class') 
#def greet():
# print("Good morning")           
# yield
 #print("Good evening")           


 #class TestSample:

  #   def test_login(self, greet):
   #      print("login executing")

    # def test_signup(self, greet):
       #  print("signup executing")

    # def test_reg(self, greet):
      #   print("reg executing")

    # def test_logout(self, greet):
     #    print("logout executing")





   # @pytest.fixture(scope='module', autouse=True)
# def greet():
#     print("Good morning")           ## setup
#     yield
#     print("Good evening")           ## teardown
#
# def test_signup():
#     print("signup executing")
#
# def test_cart():
#     print("cart executing")
#
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_reg(self):
#         print("reg executing")
#
# class TestExample:
#
#     def test_wishlist(self):
#         print("wishlist executing")
#
#
#     def test_logout(self):
#         print("logout executing")

      
################################################################################################################




import time


from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option('detach', True)

@pytest.fixture(scope='class')
def launching_browser():
    driver =webdriver.Chrome(opts)
    driver.implicitly_wait(10)
    driver.get('https://demowebshop.tricentis.com/')
    time.sleep(2)
    yield driver
    driver.close()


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


class TestLogin:

    def test_login_link(self, launching_browser):
        launching_browser.find_element('xpath', '//a[text()="Log in"]').click()

    def test_login_email(self, launching_browser):
        launching_browser.find_element('id', 'Email').send_keys('ram@gmail.com')

    def test_login_pwd(self, launching_browser):
        launching_browser.find_element('id', 'Password').send_keys('ram@12345')


