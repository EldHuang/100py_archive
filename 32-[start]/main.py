import datetime as dt
import smtplib, random
from dotenv import load_dotenv
import os

load_dotenv()

my_email = os.getenv("EMAIL")
password = os.getenv("PASSWORD")

current_time = dt.datetime.now()
day_of_the_week = current_time.weekday()

if day_of_the_week == 0:
    with open("quotes.txt", "r") as quotes:
        contents = quotes.readlines()
        quote = random.choice(contents)

    with smtplib.SMTP(host="smtp.gmail.com", port=587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs=os.getenv("TO_ADDR"),
            msg=f"Subject: Monday Motivational Quote\n\nHello! Remember: \n\n{quote}"
        )