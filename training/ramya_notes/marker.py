import pytest


#def test_login():
#    print("login executing")


#@pytest.mark.tamil
#def test_reg():
 #   print("reg executing")


#def test_logout():
#    print("logout executing")

########################################################################################################

#@pytest.mark.tamil
#@pytest.mark.nila
#def test_reg():
#    print("reg executing")


#@pytest.mark.tamil
#def test_login():
#    print("login executing")


#@pytest.mark.nila
#def test_signup():
#   print("signup executing")

#@pytest.mark.tamil
#def test_logout():
#    print("logout executing")

##############################################################################################################


@pytest.mark.sanity
class TestSample:

    def test_login(self):
        print("login executing")

    def test_reg(self):
        print("reg executing")

    def test_signup(self):
        print("signup executing")

    def test_logout(self):
        print("logout executing")