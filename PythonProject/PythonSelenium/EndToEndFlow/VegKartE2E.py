import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.implicitly_wait(2)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.find_element(By.CSS_SELECTOR, ".search-keyword").send_keys("be")
time.sleep(1)
products = driver.find_elements(By.CSS_SELECTOR, ".product")
visible_products = [pr for pr in products if pr.is_displayed()]
for product in visible_products:
    product.find_element(By.XPATH, "//div/button[text()='ADD TO CART']").click()

items = (driver.find_elements(By.XPATH, "//div[@class='cart-info']/table/tbody/tr/td[3]/strong"))
driver.find_element(By.CSS_SELECTOR, "img[alt='Cart']").click()
time.sleep(1)
cart_items = driver.find_elements(By.CSS_SELECTOR, "li[class='cart-item'] div:nth-child(2) p:nth-child(1)")
visible_cart_items = [ele for ele in cart_items if ele.is_displayed()]

assert len(visible_products) == len(visible_cart_items)

driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()
time.sleep(1)
total_amount = driver.find_elements(By.CSS_SELECTOR, "tr td:nth-child(5) p[class='amount']:nth-child(1)")
total = 0
for amount in total_amount:
    total = total + int(amount.text)
assert total == int(driver.find_element(By.CLASS_NAME, "totAmt").text)

driver.find_element(By.CLASS_NAME, "promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CLASS_NAME, "promoBtn").click()
wait = WebDriverWait(driver, 5)
wait.until(expected_conditions.presence_of_element_located((By.CLASS_NAME, "promoInfo")))
discount_per = driver.find_element(By.CLASS_NAME, "discountPerc").text
discounted_total = driver.find_element(By.CLASS_NAME, "discountAmt").text

assert float(discounted_total) == (total-(total / int(discount_per[0:2])))

driver.find_element(By.XPATH, "//button[text()='Place Order']").click()
time.sleep(1)
country_dropdown = Select(driver.find_element(By.XPATH, "//div[@class='wrapperTwo']/div/select"))
country_dropdown.select_by_visible_text("Albania")
driver.find_element(By.CSS_SELECTOR, ".chkAgree").click()
driver.find_element(By.XPATH, "//button[text()='Proceed']").click()






