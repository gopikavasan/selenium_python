from selenium.webdriver.common.by import By

from PageObjects.shopping_page import ShopPage
from utils.browserutils import BrowserUtils

class LoginPage(BrowserUtils):

    def __init__(self, driver):

        self.driver = driver
        super().__init__(driver)
        self.username = (By.ID, "username")
        self.password = (By.NAME, "password")
        self.sign_in_button = (By.ID, "signInBtn")

    def login(self, username, password):
        self.driver.find_element(*self.username).send_keys(username)
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.sign_in_button).click()
        shop_page = ShopPage(self.driver)
        return shop_page