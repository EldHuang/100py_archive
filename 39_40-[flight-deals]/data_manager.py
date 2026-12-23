import requests_cache
from keys import *

class DataManager:
    def __init__(self):
        self.from_airports = []
        self.to_airports = []
        self.high_price = []

        # ==================================== FETCHING RESPONSE ==================================== #
        self.session_sheet = requests_cache.CachedSession('sheetCache', expire_after = -1)
        self.response = self.session_sheet.get(url=SHEETY_GET_URL, headers=SHEETY_HEADERS)

        if self.response.from_cache:
            print("Sheets: From Cache")
        else:
            print("Sheets: From API")

        self.response = self.response.json()

        # ==================================== ADD DATA TO VAR. ==================================== #
        for flight in self.response["flights"]:
            self.from_airports.append(flight["from"])
            self.to_airports.append(flight["to"])
            self.high_price.append(flight["high"])

        # ==================================== TEST STATEMENTS ==================================== #
        print(self.response)
        print(self.to_airports)
        print(self.from_airports)
        print(self.high_price)

