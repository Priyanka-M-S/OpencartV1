from selenium.webdriver.common.by import By

class MyAccountPage:

    txt_myaccount_xpath = "//h2[normalize-space()='My Account']"
    lnk_logout_xpath = "//div[@class='list-group']//a[contains(@href,'logout')]"

    def __init__(self, driver):
        self.driver = driver

    def isMyAccountPageExists(self):
        try:
            return self.driver.find_element(
                By.XPATH,
                self.txt_myaccount_xpath
            ).is_displayed()
        except:
            return False

    def clickLogout(self):
        self.driver.find_element(
            By.XPATH,
            self.lnk_logout_xpath
        ).click()