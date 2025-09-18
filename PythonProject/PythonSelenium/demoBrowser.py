import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.service import Service
from selenium.webdriver.support.select import Select

# service_obj = Service("/Users/sriram.r/Downloads/chromedriver-mac-x64/chromedriver")
# driver = webdriver.Chrome(service=service_obj)
driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice")
# print(driver.title)
# print(driver.current_url)
driver.find_element(By.CSS_SELECTOR, "input[name='name']").send_keys("Gopika")
driver.find_element(By.NAME, "email" ).send_keys("gopika@gmail.com")
driver.find_element(By.ID, "exampleInputPassword1").send_keys("Password")
driver.find_element(By.ID, "exampleCheck1").click()
#dropdown selection
dropdown = Select(driver.find_element(By.ID,"exampleFormControlSelect1"))
dropdown.select_by_index(0)
dropdown.select_by_visible_text("Female")

driver.find_element(By.CSS_SELECTOR,"#inlineRadio1").click()
driver.find_element(By.XPATH,"//input[@class = 'btn btn-success']").click()
message = driver.find_element(By.CLASS_NAME, "alert-success").text
print(message)
assert "Success" in message

driver.find_element(By.XPATH, "//input[@type = 'text']").clear()
driver.find_element(By.XPATH,"//input[@type='text']").send_keys("GopikaSrinivasan")
time.sleep(2)

