# Sign up for a fake newsletter

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)


driver = webdriver.Chrome(chrome_options)
driver.get(url="https://appbrewery.github.io/fake-newsletter-signup/index.html")

firstName = driver.find_element(By.NAME, "fName")
firstName.send_keys("Eldridge")
lastName = driver.find_element(By.NAME, "lName")
lastName.send_keys("Huang")
email = driver.find_element(By.NAME, "email")
email.send_keys(f"eldridge.huang12@gmail.com{Keys.ENTER}")
