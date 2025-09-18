import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/windows")
driver.find_element(By.LINK_TEXT, "Click Here").click()
time.sleep(1)
windowsOpened = driver.window_handles

driver.switch_to.window(windowsOpened[1])
assert driver.find_element(By.TAG_NAME, "h3").text == "New Window"
driver.close()
driver.switch_to.window(windowsOpened[0])

driver.switch_to.f
