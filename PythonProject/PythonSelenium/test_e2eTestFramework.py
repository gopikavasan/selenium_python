import json
import os.path
import sys

import pytest
from selenium import webdriver



sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

test_data_path = '../data/test_e2eTestFramework.json'
with open(test_data_path) as f:
    test_data = json.load(f)
    test_list = test_data["data"]

from PageObjects.login import LoginPage
from PageObjects.shopping_page import ShopPage

@pytest.mark.parametrize("test_list_item", test_list)
def test_e2e(browserInstance, test_list_item):
    driver = browserInstance
    loginPage = LoginPage(driver)
    print(loginPage.getTitle())
    shopPage = loginPage.login(test_list_item["userEmail"], test_list_item["userPassword"])
    shopPage.add_product_to_cart(test_list_item["productName"])
    print(shopPage.getTitle())
    checkout = shopPage.goToCart()
    checkout.checkout_prod()
    checkout.enter_country("ind")
    checkout.validation()
    print(checkout.getTitle())





