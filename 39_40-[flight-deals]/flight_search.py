import requests_cache, serpapi
from data_manager import DataManager
from datetime import datetime, timedelta
from keys import *

class FlightSearch:
    def __init__(self):
        self.dataManager = DataManager()
        self.flight_parameters = {}
        self.all_flights = []
        self.response = ""

        self.today = datetime.now()
        self.six_months = (self.today + timedelta(weeks=26)).strftime("%Y-%m-%d")
        self.today = self.today.strftime("%Y-%m-%d")

        self.session_search = requests_cache.CachedSession('searchCache', expire_after=-1)

        self.search_flights()

    def search_flights(self):
        for flights in range(0, len(self.dataManager.response["flights"])):
            self.flight_parameters = {
                "engine": "google_flights",
                "api_key": FLIGHT_API,
                "no_cache": "false",

                "departure_id": self.dataManager.from_airports[flights],
                "arrival_id": self.dataManager.to_airports[flights],

                "outbound_date": self.today,
                "return_date": self.six_months,

                "type": 1, # 1, ROUND TRIP; 2, ONE WAY; 3, MULTI-CITY
                "travel_class": 1, # 1 ECON; 2 PRE ECON; 3 BUSINESS; 4 FIRST
                "show_hidden": "true", # VIEW MORE FLIGHTS

                "max_price": self.dataManager.high_price[0],
                "layover_duration": "90,180", # FROM X TO Y
            }

            self.response = self.session_search.get(url=FLIGHT_ENDPOINT, params=self.flight_parameters)

            if self.response.from_cache:
                print("Search: From Cache")
            else:
                print("Search: From API")

            self.response = self.response.json()
            self.all_flights.append(self.response)

            print(self.response)
            print(self.all_flights)
