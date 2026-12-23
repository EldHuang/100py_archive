from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get(url="https://en.wikipedia.org/wiki/Main_Page")
active_pages = driver.find_element(By.ID, "mwDw")
print(f"{active_pages.text} active pages right now")

driver.quit()