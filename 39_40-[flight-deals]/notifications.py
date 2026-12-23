from flight_search import FlightSearch
import smtplib
from keys import *

class Notifications:
    def __init__(self):
        self.connection = None
        self.flight_keys = []
        self.index = 0
        self.flight_search = FlightSearch()
        self.flightData = self.flight_search.all_flights

        self.search_params = self.flightData[0]["search_parameters"]

        for flight in range(0, len(self.flightData)):
            if "error" not in self.flightData[flight].keys():
                print(f"{flight}: Flights found")
                self.flight_keys.append(flight)
                self.send_email()
            else:
                print(f"{flight}: No Flights Found")

    def send_email(self):
        self.connection = smtplib.SMTP(host=HOST, port=PORT)
        self.connection.starttls()
        self.connection.login(user=GOOGLE_EMAIL, password=GOOGLE_PASSWORD)
        self.connection.sendmail(
            from_addr=GOOGLE_EMAIL,
            to_addrs=ARRIVAL_EMAIL,
            msg=f"Subject: Flight Deals from to {self.search_params["departure_id"]} to {self.search_params["arrival_id"]}\n\nHi {RECIPIENT_NAME},\n    Flights from {self.search_params["departure_id"]} to {self.search_params["arrival_id"]} have been found that fit in your parameters requested. Below are the details.\n\nFlight Number: {self.flightData[self.flight_keys[self.index]]["other_flights"][0]["flights"][0]["flight_number"]}\nPrice: {self.flightData[self.flight_keys[self.index]]["other_flights"][0]["price"]}\n- Eldridge"
        )

        self.index += 1
