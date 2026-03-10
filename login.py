from pages.base import Base
import time

class Login(Base):
    def get_url(self,url):
        self.open_url(url)
        time.sleep(30)

    def goback(self):
        self.driver.back()
