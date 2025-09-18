import time

from selenium import webdriver
from selenium.webdriver.common.by import By

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/seleniumPractise")
driver.find_element(By.CSS_SELECTOR, ".search-keyword").send_keys("be")
results = driver.find_elements(By.XPATH,"//div[@class='product']")
count = len(results)
print(count)
assert count > 0
time.sleep(2)
exp_prod_list = ['Cucumber - 1 Kg', 'Beetroot - 1 Kg', 'Beans - 1 Kg', 'Raspberry - 1/4 Kg', 'Strawberry - 1/4 Kg']
actual_prod= driver.find_elements(By.XPATH, "//div/div/div/h4")
actual_prod_list = []
for prod in actual_prod:
    actual_prod_list.append(prod.text)
print(actual_prod_list)
assert exp_prod_list == actual_prod_list

for result in results:
    result.find_element(By.XPATH, "div/button").click()

driver.find_element(By.CSS_SELECTOR, "img[alt='Cart']").click()
driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()
cart_value = driver.find_elements(By.CSS_SELECTOR, "tr td:nth-child(5) p")
sum1 = 0
for value in cart_value:
    sum1 += int(value.text)
total = driver.find_element(By.CSS_SELECTOR, ".totAmt")

assert sum1 == int(total.text)

driver.find_element(By.CSS_SELECTOR, ".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR, ".promoBtn").click()
wait = WebDriverWait(driver,7)
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR,".promoInfo")))
print(driver.find_element(By.CLASS_NAME, "promoInfo").text)
disc_tot = float(driver.find_element(By.CSS_SELECTOR, ".discountAmt").text)
exp_disc_amt = sum1 - ( sum1 * (10/100))
assert exp_disc_amt == disc_tot






