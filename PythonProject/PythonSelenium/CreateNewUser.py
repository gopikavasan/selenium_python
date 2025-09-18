import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()

driver.get("https://rahulshettyacademy.com/client/#/auth/login")
#Register and create a new account providing firstName, lastName, email, phone number,occupation, sex
# driver.find_element(By.CLASS_NAME, "login-wrapper-footer-text").click()
# driver.find_element(By.ID, "firstName").send_keys("Gopika")
# driver.find_element(By.CSS_SELECTOR, "#lastName").send_keys("Srinivasan")
# driver.find_element(By.ID, "userEmail").send_keys("gopika5@gmail.com")
# driver.find_element(By.XPATH, "//input[@formcontrolname='userMobile']").send_keys("9876543342")
# occ_drpdwn = Select(driver.find_element(By.CSS_SELECTOR, ".custom-select"))
# occ_drpdwn.select_by_visible_text("Engineer")
# driver.find_element(By.CSS_SELECTOR, "input[value='Female']").click()
# driver.find_element(By.ID, "userPassword").send_keys("Test@123")
# driver.find_element(By.ID, "confirmPassword").send_keys("Test@123")
# driver.find_element(By.XPATH, "//input[@type='checkbox']").click()
# driver.find_element(By.CSS_SELECTOR, "input[type=submit]").click()
# time.sleep(2)
# print(driver.find_element(By.CLASS_NAME, "headcolor").text)
# assert(driver.find_element(By.CLASS_NAME, "headcolor").text == "Account Created Successfully")

#Change password of an existing email id. provide emailid, new and confirm password.
driver.find_element(By.LINK_TEXT, "Forgot password?").click()
driver.find_element(By.XPATH, "//form/div[1]/input").send_keys("gopika@gmail.com")
driver.find_element(By.CSS_SELECTOR, "form div:nth-child(2) input").send_keys("Test@123")
driver.find_element(By.ID, "confirmPassword").send_keys("Test@123")
driver.find_element(By.XPATH, "//button[text()='Save New Password']").click()
