import time
from select import select

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from PythonSelenium.EndtoEnd import success_msg

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()
title = driver.title
print(title)
print(driver.current_url)
driver.find_element(By.NAME, "name").send_keys("Gopika Srinivasan")
actual_text = driver.find_element(By.NAME, "name").get_attribute("value")
print(actual_text)
assert actual_text == "Gopika Srinivasan", f"actual_text '{actual_text}'"
driver.find_element(By.XPATH, "//input[@name='email']").send_keys("gopikavasan@gmail.com")
assert (driver.find_element(By.XPATH, "//input[@name='email']").get_attribute("value") == "gopikavasan@gmail.com")
driver.find_element(By.ID, "exampleInputPassword1").send_keys("Vid@2018")
driver.find_element(By.CSS_SELECTOR,"#exampleCheck1").click()
assert(driver.find_element(By.CSS_SELECTOR,"#exampleCheck1").is_selected())

dropdown = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
dropdown.select_by_visible_text("Female")
assert(dropdown.first_selected_option.text == "Female")
driver.find_element(By.ID,"inlineRadio2").click()
assert (driver.find_element(By.ID,"inlineRadio2").is_selected())
driver.find_element(By.CSS_SELECTOR, "input[name=bday]").send_keys("01/28/1990")
assert (driver.find_element(By.CSS_SELECTOR, "input[name=bday]").get_attribute("value") == "1990-01-28")

assert(driver.find_element(By.XPATH, "(//input[@type='text'])[3]").get_attribute("value") == "Gopika Srinivasan")

driver.find_element(By.XPATH, "//input[@type='submit']").click()

success_msg = driver.find_element(By.CLASS_NAME, "alert-success").text

print(success_msg)

if success_msg is not None:
    print(success_msg)






