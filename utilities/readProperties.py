import configparser
import os

config = configparser.RawConfigParser()
config.read(os.path.abspath(os.curdir)+'\\configurations\\config.ini')

class ReadConfig:
    @staticmethod
    def getApplicationURL():
        url=(config.get('commonInfo','baseURL'))
        return url

    @staticmethod
    def getUseremail():
        username=(config.get('commonInfo','email'))
        return username

    @staticmethod
    def getPassword():
        password=config.get('commonInfo','password')
        return password



#testing above methids-optional code
#print(ReadConfig.getApplictionURL())
#print(ReadConfig.getUseremail())
#print(ReadConfig.getPassword())
