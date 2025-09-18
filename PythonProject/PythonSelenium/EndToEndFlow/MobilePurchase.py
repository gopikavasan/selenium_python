from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from PythonSelenium.EndtoEnd import success_msg

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice")
driver.implicitly_wait(5)
driver.find_element(By.LINK_TEXT, "Shop").click()

mobile_body = driver.find_elements(By.XPATH, "//div[@class ='card h-100']")
for mobile in mobile_body:
    mobile_text = mobile.find_element(By.XPATH, "div/h4/a").text
    print(mobile_text)
    if mobile_text == "Blackberry":
        mobile.find_element(By.XPATH, "div/button").click()
driver.find_element(By.CSS_SELECTOR, "a[class*='btn-primary']").click()
driver.find_element(By.CSS_SELECTOR, "button[class*='btn-success']").click()

driver.find_element(By.ID, "country").send_keys("India")
wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.presence_of_element_located((By.XPATH, "//div[@class='suggestions']/ul/li/a")))
dropdown = driver.find_elements(By.XPATH, "//div[@class='suggestions']/ul/li/a")

for country in dropdown:
    if country.text == "India":
        country.click()
driver.find_element(By.XPATH, "//label[@for='checkbox2']").click()
driver.find_element(By.CSS_SELECTOR, "input[class*='btn-success']").click()

success_msg = driver.find_element(By.CSS_SELECTOR, "div[class*='alert-success']").text

assert "Success! Thank you!" in success_msg
