from time import sleep
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, ElementNotInteractableException, ElementClickInterceptedException

load_dotenv()

USERNAME = os.getenv("USERNAME")
PASSWORD = os.getenv("PASSWORD")

class InstaFollower:
    def __init__(self):
        chromeOptions = webdriver.ChromeOptions()
        chromeOptions.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chromeOptions)
        self.driver.get(url="https://app.100daysofpython.dev/services/share-a-naan")

    def login(self):
        # Log into account
        sleep(0.75)
        username = self.driver.find_element(By.NAME, "username")
        username.send_keys(USERNAME)
        password = self.driver.find_element(By.NAME, "password")
        password.send_keys(PASSWORD)
        loginBtn = self.driver.find_element(By.CLASS_NAME, "naan-welcome-submit")
        loginBtn.click()

        # Dismiss Notifications
        sleep(0.75)
        for click in range(0, 2):
            button = self.driver.find_elements(By.CLASS_NAME, "naan-popup-dismiss")
            button[click].click()

    def find_followers(self):
        # Go to chefsteps account page
        self.driver.get(url="https://app.100daysofpython.dev/services/share-a-naan/u/chefsteps")

        # Click Followers button
        followersBtn = self.driver.find_element(By.CLASS_NAME, "naan-followers-link")
        followersBtn.click()

        # Scroll down to generate all followers
        a = self.driver.find_element(By.CLASS_NAME, "followers-scroll")
        for _ in range(0, 5):
            sleep(0.1)
            self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", a)

    def follow(self):
        followButtons = self.driver.find_elements(By.CLASS_NAME, "naan-follow-btn")

        # Follow every single person
        for person in followButtons:
            sleep(0.5)
            try:
                person.click()
            except NoSuchElementException, ElementNotInteractableException, ElementClickInterceptedException:
                pass

            try:
                cancelUnfollow = self.driver.find_element(By.CLASS_NAME, "naan-unfollow-cancel")
                cancelUnfollow.click()
            except NoSuchElementException, ElementNotInteractableException, ElementClickInterceptedException:
                pass
