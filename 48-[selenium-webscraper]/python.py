from selenium import webdriver
from selenium.webdriver.common.by import By

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get(url="https://www.python.org")

# Horrible organization and skills below
upcoming_events = driver.find_elements(By.XPATH, "//*[@id='content']/div/section/div[2]/div[2]/div/ul")
upcoming_events = [element.text for element in upcoming_events][0].split("\n")

upcoming_events_dict = {}

print(upcoming_events)
for event in range(len(upcoming_events)):
    if event % 2 == 0:
        upcoming_events_dict[int(event/2)] = {"Date": upcoming_events[event], "Event": upcoming_events[event+1]}

print(upcoming_events_dict)

driver.quit()

