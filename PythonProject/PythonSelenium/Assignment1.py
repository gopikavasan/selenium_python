import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from PythonSelenium.childwindow import windowsOpened
from PythonSelenium.demoBrowser import dropdown

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/loginpagePractise/")
driver.implicitly_wait(5)
driver.find_element(By.LINK_TEXT, "Free Access to InterviewQues/ResumeAssistance/Material").click()
windowsOpened1 = driver.window_handles

driver.switch_to.window(windowsOpened1[1])
# email_id = driver.find_element(By.CSS_SELECTOR, "p[class = 'im-para red'] strong a").text
# print(email_id)
word = driver.find_element(By.CSS_SELECTOR, "p[class = 'im-para red']").text
email_id_list = word.split(sep=" ")
print(email_id_list[4])
assert email_id_list[4] == "mentor@rahulshettyacademy.com"
driver.close()
driver.switch_to.window(windowsOpened1[0])
driver.find_element(By.NAME, "username").send_keys(email_id_list[4])
driver.find_element(By.ID, "password").send_keys("learning")
driver.find_element(By.XPATH, "//input[@value ='user']").click()
time.sleep(2)
driver.find_element(By.XPATH, "//button[@id='okayBtn']").click()

dropdown1= Select(driver.find_element(By.CSS_SELECTOR, "div select[class ='form-control']"))

dropdown1.select_by_visible_text("Teacher")
driver.find_element(By.CSS_SELECTOR, "input[name ='terms']").click()
driver.find_element(By.CSS_SELECTOR, "input[name='signin']").click()
time.sleep(2)
invalid_text = driver.find_element(By.CSS_SELECTOR, "form div[class ='alert alert-danger col-md-12']").text
print(invalid_text)


