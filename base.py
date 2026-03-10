from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
import time

class Base:

    def __init__(self):
        self.driver = webdriver.Chrome()
        self.wait = WebDriverWait(self.driver, 90)
    def open_url(self, url):
        self.driver.get(url)
       

    
    