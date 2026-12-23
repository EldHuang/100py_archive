import requests, os
from datetime import datetime

APP_ID = os.environ.get("APP_ID")
API_KEY = os.environ.get("API_KEY")
AUTH = os.environ.get("AUTH")

WORKOUT_URL = "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"
POST_URL = "https://api.sheety.co/f2cfad3d956243bbeb55175d900f847e/38-[myWorkouts]/workouts"

today = str(datetime.now()).split(" ")
date = today[0]
time = today[1][:8]

user_input = input("Input Exercise Description >>> ")

WORKOUT_PARAMS = {
    "query": user_input,
    "weight_kg": 50,
    "height_cm": 171,
    "age": 14,
    "gender": "male",
}

headers_workout = {
    "x-app-id": APP_ID,
    "x-app-key": API_KEY,
}

headers_sheety = {
    "Authorization": AUTH
}

workout_response = requests.post(url=WORKOUT_URL, headers=headers_workout, json=WORKOUT_PARAMS).json()["exercises"][0]

POST_PARAMS = {
    "workout": {
        "date": date,
        "time": time,
        "exercise": workout_response["name"],
        "duration": float(workout_response["duration_min"]),
        "calories": workout_response["nf_calories"],
        "rawUserInput": user_input
    }
}

sheety_response = requests.post(url=POST_URL, headers=headers_sheety, json=POST_PARAMS)

print(workout_response)
print("\n\n\n")
print(sheety_response)
print(sheety_response.text)