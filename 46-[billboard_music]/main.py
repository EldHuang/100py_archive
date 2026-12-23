from bs4 import BeautifulSoup
import requests
from ytmusicapi import YTMusic

# ============================= BILLBOARD SONGS ============================= #
print("This program is using a practice site. Not all date values work.")
user_input = input("What is the date? (YYYY-MM-DD) ")

response = requests.get(url=f"https://appbrewery.github.io/bakeboard-hot-100/{user_input}/")
response.raise_for_status()
response = response.text

soup = BeautifulSoup(response, "html.parser")

chart_list = soup.select(selector="div.chart-list div.chart-entry div.chart-entry__info h3")
chart_list = [song.text for song in chart_list]

# ============================= YT MUSIC ============================= #

ytMusic = YTMusic("browser.json")

playlist = ytMusic.create_playlist(f"{user_input} Billboard 100", description="Day 46 of 100 Days of Code Udemy Project. Using Bakeboard (Billboard fixed for course) Top 100, make a request to get all the top songs, and add them to a playlist in YTMusic")

for song in chart_list:
    search_results = ytMusic.search(song, filter="songs")
    try:
        ytMusic.add_playlist_items(playlist, [search_results[0]['videoId']])
        print(f"Song Added: {song}")
    except Exception as error:
        print(f"Error: {type(error)}")
        pass


