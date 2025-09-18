import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()

driver.get("https://rahulshettyacademy.com/dropdownsPractise/")

driver.find_element(By.CSS_SELECTOR, "#autosuggest").send_keys("Ind")

time.sleep(1)

countries = driver.find_elements(By.CSS_SELECTOR, "li[class='ui-menu-item'] a")

print(countries)

for country in countries:
    if country.text == "India":
        country.click()
        break

assert driver.find_element(By.CSS_SELECTOR, "#autosuggest").get_attribute("value") == "India"

driver.find_element(By.XPATH, "//td/label[text()='One Way']").is_selected()
driver.find_element(By.CSS_SELECTOR, "#ctl00_mainContent_ddl_originStation1_CTXT").click()
driver.find_element(By.CSS_SELECTOR, "#ctl00_mainContent_ddl_originStation1_CTXT").send_keys("MAA")
assert "MAA" in driver.find_element(By.CSS_SELECTOR, "#ctl00_mainContent_ddl_originStation1_CTXT").get_attribute("value")
time.sleep(1)
driver.find_element(By.ID, "ctl00_mainContent_ddl_destinationStation1_CTXT").click()
driver.find_element(By.ID, "ctl00_mainContent_ddl_destinationStation1_CTXT").send_keys("TCR")
assert "TCR" in driver.find_element(By.NAME, "ctl00_mainContent_ddl_destinationStation1_CTXT").get_attribute("value")
time.sleep(1)

# driver.find_element(By.CSS_SELECTOR, "input[name = 'ctl00$mainContent$view_date1']").click()

calender = driver.find_element(By.XPATH, "//div[@class='ui-datepicker-title']").text
depart_expected_month_year = "July 2019"
depart_expected_date = "15"
while calender != depart_expected_month_year:
    calender = driver.find_element(By.XPATH, "//div[@class='ui-datepicker-title']").text
    if calender == depart_expected_month_year:
        dates = driver.find_elements(By.CSS_SELECTOR, ".ui-datepicker-group-first td")
        for date in dates:
            if date.text == (depart_expected_date):
                print(f"The selected date is {date.text}")
                date.click()
                break
    else:
        driver.find_element(By.CSS_SELECTOR, ".ui-datepicker-next").click()
        time.sleep(1)
        # continue
print(driver.find_element(By.CSS_SELECTOR, "input[name = 'ctl00$mainContent$view_date1']").get_attribute("value"))

driver.find_element(By.ID, "divpaxinfo").click()
time.sleep(1)
actual_adult_count = driver.find_element(By.ID, "spanAudlt").text
actual_child_count = driver.find_element(By.ID, "spanChild").text
actual_infant_count = driver.find_element(By.ID, "spanInfant").text
expected_adult_count = "3"
expected_child_count = "2"
expected_infant_count = "1"
while (actual_adult_count != expected_adult_count) or (actual_child_count != expected_child_count) or (actual_infant_count != expected_infant_count):
    if actual_adult_count == expected_adult_count:
        if actual_child_count == expected_child_count:
            if actual_infant_count == expected_infant_count:
                driver.find_element(By.ID, "btnclosepaxoption").click()
                break
            else:
                driver.find_element(By.ID, "hrefIncInf").click()
                actual_infant_count = driver.find_element(By.ID, "spanInfant").text
        else:
            driver.find_element(By.ID, "hrefIncChd").click()
            actual_child_count = driver.find_element(By.ID, "spanChild").text
    else:
        driver.find_element(By.ID, "hrefIncAdt").click()
        actual_adult_count = driver.find_element(By.ID, "spanAudlt").text
        print(actual_adult_count)
driver.find_element(By.ID, "ctl00_mainContent_chk_friendsandfamily").click()
assert driver.find_element(By.ID, "ctl00_mainContent_chk_friendsandfamily").is_selected()

driver.find_element(By.ID, "ctl00_mainContent_btn_FindFlights").click()