from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/seleniumPractise")

driver.find_element(By.LINK_TEXT, "Top Deals").click()

driver.find_element(By.XPATH, "//span[text() ='Veg/fruit name']").click()
