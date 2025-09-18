from openpyxl.xml.constants import XPROPS_NS
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait



driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/upload-download-test/index.html")
driver.implicitly_wait(5)
driver.find_element(By.ID, "downloadButton").click()
fruits = ['Mango', 'Apple', 'Papaya', 'Banana', 'Kivi', 'Orange']


upload = driver.find_element(By.CSS_SELECTOR, "input[type='file']")
upload.send_keys("/Users/sriram.r/Downloads/Untitled_spreadsheet.xlsx")
print("Test")
wait = WebDriverWait(driver, 5)
wait.until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".Toastify__toast-container div:nth-child(2)")))
print(driver.find_element(By.CLASS_NAME, "Toastify__toast-container").text)

priceColumn = driver.find_element(By.XPATH, "//div[text()='Price']").get_attribute('data-column-id')

for fruit in fruits :
    price = driver.find_element(By.XPATH, "//div[text()='"+fruit+"']/parent::div/parent::div/div[@id='cell-"+priceColumn+"-undefined']").text
    print(f'The price of {fruit} is {price}')
