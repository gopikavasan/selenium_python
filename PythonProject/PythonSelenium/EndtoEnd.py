

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice")
driver.implicitly_wait(5)
driver.find_element(By.LINK_TEXT, "Shop").click()

products = driver.find_elements(By.XPATH, "//div[@class = 'card h-100']")

for product in products :
    product_name = product.find_element(By.XPATH, "div/h4/a")
    if product_name == "Blackberry":
        product.find_element(By.XPATH, "div/button").click()
driver.find_element(By.CSS_SELECTOR, "a[class*='btn-primary']").click()

driver.find_element(By.CSS_SELECTOR, "button[class*='btn-success']").click()

driver.find_element(By.ID, "country").send_keys("Ind")
wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.presence_of_element_located((By.LINK_TEXT, "India")))
driver.find_element(By.LINK_TEXT, "India").click()
# countries = driver.find_elements(By.XPATH, "//div[@class = 'suggestions']/ul")
#
# for country in countries:
#     print(country.text)
#     if country.text == 'India':
#         country.click()
driver.find_element(By.CSS_SELECTOR, "div[class='checkbox checkbox-primary']").click()
driver.find_element(By.CSS_SELECTOR, "input[value='Purchase']").click()

success_msg = driver.find_element(By.CSS_SELECTOR, "div[class*='alert-success']").text
print(success_msg)
assert "Success! Thank you! Your order will be delivered in next few weeks :-)." in success_msg

