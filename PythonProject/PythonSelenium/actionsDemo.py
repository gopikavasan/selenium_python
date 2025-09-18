from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.implicitly_wait(2)

action = ActionChains(driver)
#whenever we perform an action using selenium, we should use perform for the sequence of actions to happen
action.move_to_element(driver.find_element(By.ID, "mousehover")).perform()
action.click(driver.find_element(By.LINK_TEXT, "Top")).perform()
expected_url = "https://rahulshettyacademy.com/AutomationPractice/#top"
current_url = driver.current_url
assert expected_url == current_url


