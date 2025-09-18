import selenium.webdriver.common.driver_finder
from selenium.webdriver.common.by import By

from PageObjects.checkout_confirmation import CheckoutConfirmation
from utils.browserutils import BrowserUtils


class ShopPage(BrowserUtils):
    def __init__(self, driver):
        self.driver = driver

        super().__init__(driver)
        self.shop = (By.LINK_TEXT, "Shop")
        self.prods = By.XPATH, "//div[@class = 'card h-100']"
        self.checkout = (By.CSS_SELECTOR, "a[class*='btn-primary']")
        pass

    def add_product_to_cart(self, product_name):

        self.driver.find_element(*self.shop).click()

        products = self.driver.find_elements(*self.prods)

        for product in products:
            productName = product.find_element(By.XPATH, "div/h4/a")
            if productName == product_name:
                product.find_element(By.XPATH, "div/button").click()

    def goToCart(self):
        self.driver.find_element(*self.checkout).click()
        checkout = CheckoutConfirmation(self.driver)
        return checkout