from bs4 import BeautifulSoup
import requests

response = requests.get(url="https://editorial.rottentomatoes.com/guide/best-movies-21st-century/").text

soup = BeautifulSoup(response, features="html.parser")
titles = soup.select(selector="div.meta-title-wrapper a.meta-title")

titles = [title.text for title in titles]

with open("top-100-movies.txt", "w") as clear_file:
    clear_file.write("")

with open("top-100-movies.txt", "a") as file:
    number = 1
    for title in titles:
        file.write(f"{number}) {title}\n")
        number += 1