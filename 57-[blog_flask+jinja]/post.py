import requests

class Post:
    def __init__(self):
        self.response = requests.get(url="https://api.npoint.io/c790b4d5cab58020d391").json()

    def render(self, number):
        post = self.response[number-1]
        body_text = post["body"]
        title = post["title"]
        subtitle = post["subtitle"]

        return body_text, title, subtitle