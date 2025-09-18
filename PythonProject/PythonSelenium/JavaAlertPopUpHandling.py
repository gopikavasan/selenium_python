import time

from selenium import webdriver
from selenium.webdriver.common.by import By
name = "Gopika"
driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice")

driver.find_element(By.NAME, "enter-name").send_keys(name)
driver.find_element(By.CSS_SELECTOR, "#alertbtn").click()
alert = driver.switch_to.alert
alertText = alert.text
print(alertText)
assert alertText[6:6+len(name)] == name
alert.accept()

driver.find_element(By.CSS_SELECTOR, "#name").send_keys(name)
driver.find_element(By.XPATH, "//input[@value='Confirm']").click()
alertText = alert.text
print(alertText)
assert name in alertText
time.sleep(2)
alert.dismiss()