
import os

import pytest
from pytest_metadata.plugin import metadata_key
from selenium import webdriver

from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.firefox.service import Service as FirefoxService

from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from datetime import datetime


@pytest.fixture()
def setup(browser):

    if browser == "edge":
        driver = webdriver.Edge(
            service=EdgeService(EdgeChromiumDriverManager().install())
        )
        print("Launching Edge browser.......")

    elif browser == "firefox":
        driver = webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install())
        )
        print("Launching Firefox browser.......")

    else:
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install())
        )
        print("Launching Chrome browser.......")

    yield driver
    driver.quit()


def pytest_addoption(parser):
    parser.addoption("--browser")


@pytest.fixture()
def browser(request):
    return request.config.getoption("--browser")

##pytest html report
#adding environment info to Html

def pytest_configure(config):
    config.stash[metadata_key]["Project Name"] = "Opencart"
    config.stash[metadata_key]["Module Name"] = "CustRegistration"
    config.stash[metadata_key]["Tester"] = "Priyanka"


#delete/modify
@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
    metadata.pop("Python", None)
    metadata.pop("Plugins", None)

#specifing report folder loctionand save report with timestamp
@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    config.option.htmlpath=os.path.abspath(os.curdir)+"\\reports\\"+datetime.now().strftime("%d-%m-%Y %H-%M-%S")+".html"