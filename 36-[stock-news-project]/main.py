import smtplib, datetime
from requests import *
from dotenv import load_dotenv
import os

load_dotenv()

STOCK = "NFLX"
COMPANY_NAME = "Netflix Inc"

API_KEY_STOCK = os.getenv("API_KEY_STOCK")
API_KEY_NEWS = os.getenv("API_KEY_NEWS")

APP_PASSWORD = os.getenv("APP_PASSWORD")
MY_EMAIL = os.getenv("MY_EMAIL")

up_down = ""

today_date = datetime.datetime.now().date()
yesterday_date = str(today_date - datetime.timedelta(days=1))
today_date = str(today_date)

stock_parameters = {
    "symbol": STOCK,
    "apikey": API_KEY_STOCK,
}

news_parameters = {
    "q": COMPANY_NAME,
    "from": str(datetime.datetime.now().date() - datetime.timedelta(days=5)),
    "language": "en",
    "sortBy": "relevancy",
    "apiKey": API_KEY_NEWS
}

news_pieces = {}

# =============================== GET NEWS =============================== #

def get_news():
    news_response = get(url="https://newsapi.org/v2/everything", params=news_parameters)
    news_response.raise_for_status()
    news_response = news_response.json()["articles"]

    for news_article in range(0, 3):
        current_article = news_response[news_article]
        news_pieces[news_article] = [current_article["title"], current_article["description"]]

# =============================== GET STOCK =============================== #

stock_response = get(url=f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY", params=stock_parameters)
stock_response.raise_for_status()
stock_response = stock_response.json()["Time Series (Daily)"]

today_close = float(stock_response[today_date]["4. close"])
yesterday_close = float(stock_response[yesterday_date]["4. close"])

# RETURNS x.xx,xx
percent_increase = round(today_close / yesterday_close, 4)

# =============================== SEND MAIL =============================== #

if percent_increase >= 1.05 or percent_increase <= 0.95:
    if percent_increase >= 1.05:
        up_down = "🔺"
    elif percent_increase <= 0.95:
        up_down = "🔻"

    get_news()

    message = f"Subject: {COMPANY_NAME} STOCK {up_down} {str(percent_increase)[2:]}%\n\nHey Eldridge, the stock is {up_down} by {str(percent_increase)[2:]}%.\n\nTop News Stories:\n    {news_pieces[0][0]}\n        {news_pieces[0][1]}\n\n    {news_pieces[1][0]}\n        {news_pieces[1][1]}\n\n    {news_pieces[2][0]}\n        {news_pieces[2][1]}\n\nPlease take this into consideration!\n\n     - Stock News Project"

    connection = smtplib.SMTP(host="smtp.gmail.com", port=587)
    connection.starttls()
    connection.login(user=MY_EMAIL, password=APP_PASSWORD)
    connection.sendmail(
        from_addr=MY_EMAIL,
        to_addrs=os.getenv("TO_EMAIL"),
        msg=message.encode("utf-8")
    )
else:
    print(f"Percent Increase: {percent_increase}")
    print(f"Today Date: {today_date}")
    print(f"Today Close: {today_close}")
    print(f"Yesterday Date: {yesterday_date}")
    print(f"Yesterday Close: {yesterday_close}")
    print(f"\n\nNews Pieces: \n{news_pieces}")