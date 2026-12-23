from time import sleep
from dotenv import load_dotenv
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import NoSuchElementException

load_dotenv()

class InternetSpeedTwitterBot:
    def __init__(self):
        chromeOptions = webdriver.ChromeOptions()
        chromeOptions.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chromeOptions)
        self.up = 0
        self.down = 0

    def wait(self):
        WebDriverWait(self.driver, 30).until(
            lambda driver: self.driver.execute_script("return document.readyState") == "complete"
        )

    def get_internet_speed(self):
        # GO TO INTERNET SPEED TESTER PAGE
        self.driver.get(url="https://www.speedtest.net/")
        sleep(1)

        # CLICK GO BUTTON
        goBtn = self.driver.find_element(By.XPATH, "//*[@id='root']/div/div[1]/div/div[2]/div[2]/div[2]/div/div/div[2]/div[2]/button")
        goBtn.click()

        # WAIT UNTIL INTERNET TEST HAS FINISHED
        while self.driver.current_url == "https://www.speedtest.net/":
            pass
        sleep(4)
        try:
            exitBtn = self.driver.find_element(By.XPATH, "/html/body/div[5]/div[3]/div/button")
            exitBtn.click()
        except NoSuchElementException:
            pass

        # GET DATA
        self.down = float(self.driver.find_element(By.XPATH, "//*[@id='root']/div/div[1]/div/div[2]/div[2]/div[2]/div/div/div/div[2]/div[2]/div[1]/div[1]/div/h3").text)
        self.up = float(self.driver.find_element(By.XPATH, "//*[@id='root']/div/div[1]/div/div[2]/div[2]/div[2]/div/div/div/div[2]/div[2]/div[1]/div[2]/div/h3").text)

        return self.down, self.up


    def tweet_at_provider(self, up, down):
        self.driver.get(url="https://app.100daysofpython.dev/services/y/login")

        emailField = self.driver.find_element(By.ID, "email")
        emailField.send_keys(os.getenv("EMAIL"))
        passwordField = self.driver.find_element(By.ID, "password")
        passwordField.send_keys(os.getenv("PASSWORD"))
        loginBtn = self.driver.find_element(By.CLASS_NAME, "y-login-submit")
        loginBtn.click()

        compose_button = self.driver.find_element(By.ID, "tweet-compose")
        compose_button.send_keys(f"Hey InternetProvider, why is my internet speed {self.up} Up and {self.down} Down, when I'm paying for {up} Up and {down} Down???")

        postBtn = self.driver.find_element(By.ID, "post-btn")
        postBtn.click()