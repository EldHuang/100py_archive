from dotenv import load_dotenv
import os

load_dotenv()

FLIGHT_API = os.getenv("FLIGHT_API")
FLIGHT_ENDPOINT = "https://serpapi.com/search"

SHEETY_HEADERS = {
    "Authorization": os.getenv("Authorization")
}
SHEETY_GET_URL = "https://api.sheety.co/f2cfad3d956243bbeb55175d900f847e/3940-[flightDeals]/flights"

GOOGLE_EMAIL = os.getenv("GOOGLE_EMAIL")
GOOGLE_PASSWORD = os.getenv("GOOGLE_PASSWORD")
HOST = "smtp.gmail.com"
ARRIVAL_EMAIL = os.getenv("ARRIVAL_EMAIL")
RECIPIENT_NAME = "Eldridge"
PORT = 587
