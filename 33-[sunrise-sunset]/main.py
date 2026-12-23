import datetime as dt
import requests

parameters = {
    "lat": 37.338207,
    "lng": -121.886330,
}

response = requests.get(url="https://api.sunrise-sunset.org/v2", params=parameters)

sunrise = response.json()["sunrise"].split("T")[1].split(":")[0]
sunset = response.json()["sunset"].split("T")[1].split(":")[0]
