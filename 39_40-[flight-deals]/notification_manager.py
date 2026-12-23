import smtplib
from keys import *

class NotificationManager:
    def __init__(self):
        self.connection = smtplib.SMTP(host=HOST, port=PORT)
        self.connection.starttls()
        self.connection.login(user=GOOGLE_EMAIL, password=GOOGLE_PASSWORD)
        self.connection.sendmail(
            from_addr=GOOGLE_EMAIL,
            to_addrs=ARRIVAL_EMAIL,
            msg=f"Subject: Flight Deals from "
        )