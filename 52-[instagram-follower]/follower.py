import os, logging
from dotenv import load_dotenv
from time import sleep
from random import randint
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, ElementNotInteractableException, ElementClickInterceptedException

USERNAME = os.getenv("USERNAME")
PASSWORD = os.getenv("PASSWORD")

# CHANGE FOLLOWER PAGE FOR DIFFERENT FOLLOWER PAGES
followerPage = "https://www.instagram.com/famleigh/"

class InstaFollower:
    def __init__(self):
        chromeOptions = webdriver.ChromeOptions()
        chromeOptions.add_experimental_option("detach", True)
        user_data_dir = os.path.join(os.getcwd(), "chrome_profile")
        chromeOptions.add_argument(f"--user-data-dir={user_data_dir}")
        self.driver = webdriver.Chrome(options=chromeOptions)
        self.driver.get(url="https://www.instagram.com/")

    def login(self):
        # Log into account
        try:
            sleep(randint(1, 3))
            username = self.driver.find_element(By.NAME, "email")
            username.send_keys(USERNAME)
            password = self.driver.find_element(By.NAME, "pass")
            password.send_keys(PASSWORD)
            loginBtn = self.driver.find_element(By.XPATH, "//*[@id='login_form']/div/div[1]/div/div[3]/div/div")
            loginBtn.click()

            # Dismiss Notifications
            sleep(randint(4,7))

            login_infoNotify = self.driver.find_element(By.CLASS_NAME, "x1i10hfl")
            login_infoNotify.click()
            sleep(randint(5, 10) * 0.1)
            notificationsNotify = self.driver.find_element(By.CLASS_NAME, "_a9--")
            notificationsNotify.click()
        except NoSuchElementException:
            pass

    def find_followers(self):
        # Go to famleigh account page
        self.driver.get(url=followerPage)

        # Click Followers button
        sleep(randint(1, 3))
        buttons = self.driver.find_element(By.CSS_SELECTOR, ".x1i10hfl.xjbqb8w.x1ejq31n.x18oe1m7.x1sy0etr.xstzfhl.x972fbf.x10w94by.x1qhh985.x14e42zd.x9f619.x1ypdohk.xt0psk2.x3ct3a4.xdj266r.x14z9mp.xat24cr.x1lziwak.xexx8yu.xyri2b.x18d9i69.x1c1uobl.x16tdsg8.x1hl2dhg.xggy1nq.x1a2a7pz.x5n08af.x9n4tj2._a6hd")
        buttons.click()

        # Scroll down to generate all followers
        sleep(randint(3, 7))
        a = self.driver.find_element(By.CSS_SELECTOR, ".x6nl9eh.x1a5l9x9.x7vuprf.x1mg3h75.x1lliihq.x1iyjqo2.xs83m0k.xz65tgg.x1rife3k.x1n2onr6")

        # Takes about 750 scrolls to get through whole ~3,000 followers. 1000 just in case the internet is slow
        for times in range(0, 750):
            sleep(randint(2, 15) * 0.1)
            try:
                self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", a)
            except Exception as e:
                logging.error(f"ERROR: {type(e).__name__} - {e}")
                continue
            print(times)

    def follow(self):
        followButtons = self.driver.find_elements(By.CSS_SELECTOR, "div.x1qnrgzn.x1cek8b2.xb10e19.x19rwo8q.x1lliihq.x193iq5w.xh8yej3 button._aswp._aswr._aswu._asw_._asx2")
        print(followButtons)

        # Follow every single person
        for person in followButtons:
            sleep(randint(1,4) * 0.75)
            try:
                person.click()
            except:
                pass
            try:
                cancelUnfollow = self.driver.find_element(By.CSS_SELECTOR, "._a9--._ap36._a9_1")
                cancelUnfollow.click()
            except:
                pass
            print(followButtons.index(person))