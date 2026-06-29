from selenium.webdriver.common.by import By


class AccountRegistrationPage:

    txt_firstname_name = "firstname"
    txt_lastname_name = "lastname"
    txt_email = "email"
    txt_telephone = "telephone"
    txt_password_name = "password"
    txt_confirm_password = "confirm"
    chk_policy_name = "agree"

    btn_cont_xpath = "(//input[@value='Continue'])[1]"
    text_msg_conf_xpath = "//h1[normalize-space()='Your Account Has Been Created!']"

    def __init__(self, driver):
        self.driver = driver

    def setFirstName(self, fname):
        self.driver.find_element(By.NAME, self.txt_firstname_name).send_keys(fname)

    def setLastName(self, lname):
        self.driver.find_element(By.NAME, self.txt_lastname_name).send_keys(lname)

    def setEmail(self, email):
        self.driver.find_element(By.NAME, self.txt_email).send_keys(email)

    def setTelephone(self, telephone):
        self.driver.find_element(By.NAME, self.txt_telephone).send_keys(telephone)

    def setPassword(self, pwd):
        self.driver.find_element(By.NAME, self.txt_password_name).send_keys(pwd)

    def setConfirmPassword(self, cnfpwd):
        self.driver.find_element(By.NAME, self.txt_confirm_password).send_keys(cnfpwd)

    def setPrivacyPolicy(self):
        self.driver.find_element(By.NAME, self.chk_policy_name).click()

    def clickContinue(self):
        self.driver.find_element(By.XPATH, self.btn_cont_xpath).click()

    def getConfirmMessage(self):
        try:
            return self.driver.find_element(By.XPATH, self.text_msg_conf_xpath).text
        except:
            return None
