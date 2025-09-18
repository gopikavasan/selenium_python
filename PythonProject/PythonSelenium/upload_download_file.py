import time
import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

file_path = "/Users/sriram.r/Downloads/download.xlsx"
driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/upload-download-test/index.html")
fruit_name = 'Apple'
driver.find_element(By.ID, "downloadButton").click()

def update_excel(fruit_name, column_name, price):
    book = openpyxl.load_workbook(file_path)
    sheet = book.active

    for i in range(1, sheet.max_row+1):
        for j in range(1, sheet.max_column+1):
            if sheet.cell(row=i, column=j).value == fruit_name:
                row_value = i
            if sheet.cell(row=i, column=j).value == column_name:
                column_value = j
    sheet.cell(row = row_value, column= column_value).value = price

update_excel("Apple", "price", "500")

upload_file = driver.find_element(By.CSS_SELECTOR, "input[type='file']")

upload_file.send_keys(file_path)

wait = WebDriverWait(driver, 5)
toast_locator = (By.CSS_SELECTOR, ".Toastify__toast-body div:nth-child(2)")
wait.until(expected_conditions.visibility_of_element_located(toast_locator))

print(driver.find_element(*toast_locator).text)
price_column = driver.find_element(By.XPATH, "//div[text()='Price']").get_attribute("data-column-id")
#price_column = driver.find_element(By.XPATH("//div[text()='Price']")).get_attribute("data-column-id")
actual_price = driver.find_element(By.XPATH, "//div[text()='"+fruit_name+"']/parent::div/parent::div/div[@id = 'cell-"+price_column+"-undefined']").text
print(actual_price)




