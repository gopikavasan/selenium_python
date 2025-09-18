import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice")

checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox']")
print(len(checkboxes))

for checkbox in checkboxes:
    if checkbox.get_attribute("value") == "option3":
        checkbox.click()
        time.sleep(1)
        assert checkbox.is_selected()
        break

radiobuttons = driver.find_elements(By.CSS_SELECTOR, ".radioButton")
radiobuttons[1].click()

assert driver.find_element(By.NAME, "show-hide").is_displayed()
driver.find_element(By.ID, "hide-textbox").click()
time.sleep(1)
assert not driver.find_element(By.NAME, "show-hide").is_displayed()





