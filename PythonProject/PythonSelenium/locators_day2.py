import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://rahulshettyacademy.com/client")

# driver.find_element(By.ID, "userEmail").send_keys("gopikavasan@gmail.com")
# driver.find_element(By.XPATH, "//input[@type='password']").send_keys("JayaSrini@1990")
# driver.find_element(By.NAME,"login").click()

driver.find_element(By.PARTIAL_LINK_TEXT, "Forgot password?").click()
driver.find_element(By.XPATH, "//form/div[1]/input").send_keys("demo@gmail.com")
driver.find_element(By.CSS_SELECTOR, "form div:nth-child(2) input").send_keys("Test@123")
driver.find_element(By.CSS_SELECTOR,"#confirmPassword").send_keys("Test@123")
driver.find_element(By.XPATH, "//button[text()='Save New Password']").click()
time.sleep(2)