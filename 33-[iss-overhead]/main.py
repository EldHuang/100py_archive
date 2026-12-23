import requests, smtplib, time
from datetime import datetime
from dotenv import load_dotenv
import os

def iss_overhead():
    load_dotenv()

    MY_LAT = 100
    MY_LONG = 100
    MY_EMAIL = os.getenv("EMAIL")
    MY_PASSWORD = os.getenv("PASSWORD")

    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()


    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    parameters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
    }

    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

    time_now = (datetime.now())
    hour = time_now.hour

    if MY_LAT - 5 <= iss_latitude <= MY_LAT + 5:
        if MY_LONG - 5 <= iss_longitude <= MY_LONG + 5:
            if hour >= sunset or hour <= sunrise:
                connection = smtplib.SMTP(host="smtp.gmail.com", port=587)
                connection.starttls()
                connection.login(user=MY_EMAIL, password=MY_PASSWORD)
                connection.sendmail(
                    from_addr=MY_EMAIL,
                    to_addrs=os.getenv("TO_ADDR"),
                    msg="Subject: ISS Overhead\n\nLook Up Eldridge!\n    The ISS is overhead right now!\n    Expect to see a tiny dot out in the night sky.\nDon't miss it!\n- 33-[iss-overhead]ELDRIDGE"
                )

while True:
    time.sleep(5)
    iss_overhead()