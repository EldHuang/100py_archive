from select import select

from bs4 import BeautifulSoup
import requests, smtplib, os
from dotenv import load_dotenv

load_dotenv()
myEmail = os.environ.get("FROM_EMAIL")
toEmail = os.environ.get("TO_EMAIL")
appPassword = os.environ.get("APP_PASSWORD")
URL = "https://www.amazon.com/Apple-MacBook-Laptop-18-core-20-core/dp/B0GR696CM9/ref=sr_1_2_sspa?crid=3S5E2RNE4HFZB&dib=eyJ2IjoiMSJ9.Jv6VYzEqE95bHhuWe9dcTYUcyC6tvfgY__r65u79WH5MrU43GqlfYuLLN9fxsJlXL4Ehtt4Vyu7yB7pEBX6DY4bzxOGqxZBcdwcGAYHupkBWyj7UixqSMl8c48KKgMqPKA0Dj1nd3s4LUEHbIWM0VsR78b7-70oheRoEMUetYzF9QHpN8glh7fCOVmRZ3QlL8wqgctLGYL9PqjLsSS3lbLYA_o6Y7hamVZLtujmcBGk.I_haOf07Yz6JaBYIv-AMK7wFbiYDK-qW30p6nJv9uVs&dib_tag=se&keywords=macbook%2Bpro&qid=1786044196&sprefix=macbook%2Bpr%2Caps%2C223&sr=8-2-spons&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&th=1"
setPrice = 4000
headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36",
    "Accept":"text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language":"en-US,en;q=0.5",
    "Accept-Encoding":"br,gzip"
}

response = requests.get(url=URL, headers=headers)
response.raise_for_status()
response = response.text

soup = BeautifulSoup(response, "html.parser")

product_title = soup.select_one(selector="h1#title span#productTitle").text.strip()
dollars = soup.select_one(selector="span.a-price-whole").text.split(",")
dollars = (dollars[0] + dollars[1]).split(".")[0]
cents = soup.select_one(selector="span.a-price-fraction").text
price = float(f"{dollars}.{cents}")

if price < setPrice:
    connection = smtplib.SMTP(host="smtp.gmail.com", port=587)
    connection.starttls()
    connection.login(user=myEmail, password=appPassword)
    connection.sendmail(
        from_addr=myEmail,
        to_addrs=toEmail,
        msg=f"Subject:Macbook Pro Price Below ${setPrice}\n\nThe product: {product_title} now has a price below your set price of ${setPrice}. It is now ${price}. Buy now!"
    )
else:
    print("No deals")