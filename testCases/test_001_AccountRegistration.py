import pytest

from pageObjects.HomePage import HomePage
from pageObjects.AccountRegistration import AccountRegistrationPage
from utilities import randomString
import os

from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen


class Test_001_AccountReg:
    baseURL = ReadConfig.getApplicationURL()
    logger = LogGen.loggen() #for logging

    @pytest.mark.sanity
    def test_account_reg(self,setup):
        self.logger.info("*****test_001_AccountRegistration Started ****")

        self.driver= setup
        self.driver.get(self.baseURL)
        self.logger.info("Launching Application")
        self.driver.maximize_window()

        self.hp=HomePage(self.driver)
        self.logger.info("clicking on MyAccount-->register")
        self.hp.clickMyAccount()
        self.hp.clickRegister()

        self.logger.info("Providing customer details for registration")
        self.regpage=AccountRegistrationPage(self.driver)


        self.regpage.setFirstName("John")
        self.regpage.setLastName("Candey")

        self.email=randomString.random_string_generator()+'@gmail.com'
        self.regpage.setEmail(self.email)



        self.regpage.setTelephone("6565656344")
        self.regpage.setPassword("abcxyz")
        self.regpage.setConfirmPassword("abcxyz")

        self.regpage.setPrivacyPolicy()
        self.regpage.clickContinue()

        self.confmsg=self.regpage.getConfirmMessage()
        if self.confmsg== "Your Account Has Been Created!":
            self.logger.info("Account Registration is passed")
            assert True
            self.driver.close()
        else:
            self.driver.save_screenshot(os.path.abspath(os.curdir)+"\\screenshots\\"+"test_account_reg.png")
            self.logger.error("Account Registration is failed")
            self.driver.close()
            assert False
        self.logger.info("*****test_001_Account Registration finished ****")
