from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import csv

# Program takes NYTimes Top 50 list of best recipies, and puts it into a csv.

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)

req_url = "https://cooking.nytimes.com/68861692-nyt-cooking/13395693-our-50-most-popular-recipes-of-all-time-so-far"

driver = webdriver.Chrome(options=chrome_options)
driver.get(req_url)

recipies = driver.find_elements(By.CSS_SELECTOR, "article.atoms_card__MIRyu")[:-4]

data = []

for recipie in recipies:
    name = recipie.find_element(
        By.TAG_NAME,
        "h3"
    ).text

    link = recipie.find_element(
        By.CSS_SELECTOR,
        "a.link_link__7WCQy.link_default__lKxiG"
    ).get_attribute("href")

    cook_time = recipie.find_element(
        By.CSS_SELECTOR,
        "p.pantry--ui-sm.recipecard_cookTime__jBWS9"
    ).text

    num_stars = len(recipie.find_elements(
        By.CSS_SELECTOR,
        "span.recipecard_stars__4hc6Q > *"
    ))

    num_reviews = recipie.find_element(
        By.CSS_SELECTOR,
        "p.pantry--ui-sm.recipecard_ratingLabel__CqO_g"
    ).text

    data.append({
        "name": name,
        "link": link,
        "cook_time": cook_time,
        "num_stars": num_stars,
        "num_reviews": num_reviews,
    })

headers = ["name", "link", "cook_time", "num_stars", "num_reviews"]

with open('output.csv', mode='w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=headers)
    writer.writeheader()
    writer.writerows(data)