import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
browser_sorted_veggies = []
driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/seleniumPractise")
driver.find_element(By.LINK_TEXT, "Top Deals").click()
time.sleep(3)
# wait = WebDriverWait(driver, 10)
# wait.until(expected_conditions.presence_of_element_located((By.XPATH, "//span[text()='Veg/fruit name']")))
# names = driver.find_elements(By.XPATH, "//tbody/tr/td[1]")
# len(names)

driver.find_element(By.XPATH, "//th[starts-with(@aria-label,'Veg')]/span[text()='Veg/fruit name']").click()
names = driver.find_elements(By.XPATH, "//tr/td[1]")
for name in names:
    print(name.text)
    browser_sorted_veggies.append(name.text)
veggies = browser_sorted_veggies.copy()
browser_sorted_veggies.sort()
assert browser_sorted_veggies == veggies


