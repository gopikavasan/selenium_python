from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from utils.browserutils import BrowserUtils


class CheckoutConfirmation(BrowserUtils):

    def __init__(self, driver):
        self.driver = driver
        super().__init__(driver)
        self.checkout_btn = (By.CSS_SELECTOR, "button[class*='btn-success']")
        self.country_input = (By.ID, "country")
        self.country_name = (By.LINK_TEXT, "India")
        self.checkbox = (By.CSS_SELECTOR, "div[class='checkbox checkbox-primary']")
        self.purchase = By.CSS_SELECTOR, "input[value='Purchase']"
        self.success = (By.CSS_SELECTOR, "div[class*='alert-success']")


    def checkout_prod(self):
        self.driver.find_element(*self.checkout_btn).click()

    def enter_country(self,country):
        self.driver.find_element(*self.country_input).send_keys(country)
        wait = WebDriverWait(self.driver, 10)
        wait.until(expected_conditions.presence_of_element_located(self.country_name))
        self.driver.find_element(*self.country_name).click()
        self.driver.find_element(*self.checkbox).click()
        self.driver.find_element(*self.purchase).click()

    def validation(self):
        success_msg = self.driver.find_element(*self.success).text
        print(success_msg)
        assert "Success! Thank you! Your order will be delivered in next few weeks :-)." in success_msg