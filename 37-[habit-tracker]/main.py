import requests, datetime, os
from dotenv import load_dotenv

load_dotenv()

USERNAME = os.getenv("USERNAME")
TOKEN = os.getenv("TOKEN")
DATE = datetime.datetime.now()
DATE = DATE.strftime("%Y%m%d")

user_params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes",
}

graph_params = {
    "id": "graph1",
    "name": "Hours of Code / Day Graph",
    "unit": "hour",
    "type": "float",
    "color": "sora",
    "description": "This graph shows the hours of code that I have done per day in hours.",
    "timezone": "America/Los_Angeles"
}

add_pixel_params = {
    "date": DATE,
    "quantity": "123.2322",
}

replace_params = {
    "quantity": "100",
}

headers = {
    "X-USER-TOKEN": TOKEN
}

pixela_endpoint = "https://pixe.la/v1/users"
graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"
pixel_endpoint = f"{graph_endpoint}/{graph_params["id"]}"
replace_delete_endpoint = f"{pixel_endpoint}/{DATE}"


# response_create = requests.post(url=pixela_endpoint, json=user_params)

# response_graph = requests.post(url=graph_endpoint, json=graph_params, headers=headers)

# response_add_pixel = requests.post(url=pixel_endpoint, json=add_pixel_params, headers=headers)

# response_replace = requests.put(url=replace_delete_endpoint, headers=headers, json=replace_params)

response_delete = requests.delete(url=replace_delete_endpoint, headers=headers)
print(response_delete.text)
