# import time
#
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.ie.webdriver import WebDriver
# from selenium.webdriver.support import expected_conditions
# from selenium.webdriver.support.wait import WebDriverWait
#
# chrome_options = webdriver.ChromeOptions()
# chrome_options.add_argument("headless")
# driver = webdriver.Chrome(options=chrome_options)
# driver.get("https://rahulshettyacademy.com/AutomationPractice")
#
# driver.execute_script("window.scrollBy(0, document.body.scrollHeight);")
# wait = WebDriverWait(driver,20)
# wait.until(expected_conditions.presence_of_element_located((By.LINK_TEXT, "Home")))
# time.sleep(2)
# driver.get_screenshot_as_file("test.png")
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("headless")
driver = webdriver.Chrome(options=chrome_options)

driver.get("https://rahulshettyacademy.com/AutomationPractice")

driver.execute_script("window.scrollBy(0,500);")
wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.presence_of_element_located((By.ID, "hide-textbox")))
driver.get_screenshot_as_file("screenshot.png")





