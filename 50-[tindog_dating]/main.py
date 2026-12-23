import os, time
from dotenv import load_dotenv
from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By

ChromeOptions = webdriver.ChromeOptions()
ChromeOptions.add_experimental_option("detach", True)
user_data_dir = os.path.join(os.getcwd(), "chrome_profile")
ChromeOptions.add_argument(f"--user-data-dir={user_data_dir}")
driver = webdriver.Chrome(options=ChromeOptions)

load_dotenv()

# ==================== 100DAYSOFPYTHON.DEV LOGIN ==================== #

driver.get(url="https://app.100daysofpython.dev/auth/login")

if driver.current_url == "https://app.100daysofpython.dev/auth/login":
    email = driver.find_element(By.ID, "email")
    email.send_keys(os.getenv("EMAIL"))
    password = driver.find_element(By.ID, "password")
    password.send_keys(os.getenv("PASSWORD"))
    loginBtn = driver.find_element(By.ID, "loginBtn")
    loginBtn.click()

time.sleep(1)

# ==================== TINDOG LOGIN ==================== #

driver.get(url="https://app.100daysofpython.dev/services/tindog/u/NkdoKAkHxFuEpPWsDu3Dvkd5njizeIyh")
main_window = driver.current_window_handle

try:
    tindogLoginBtn = driver.find_element(By.CLASS_NAME, "btn-tindog-login")
    tindogLoginBtn.click()
    time.sleep(0.75)

    tindogFaceBark = driver.find_element(By.CLASS_NAME, "btn-facebark")
    tindogFaceBark.click()
    time.sleep(0.75)

    popup_window = next(handle for handle in driver.window_handles if handle != main_window)
    driver.switch_to.window(popup_window)

    tindogEmail = driver.find_element(By.ID, "email")
    tindogEmail.send_keys(os.getenv("EMAIL"))
    tindogPassword = driver.find_element(By.ID, "pass")
    tindogPassword.send_keys(os.getenv("TINDOGPASS"))
    FacebarkBtn = driver.find_element(By.XPATH, "/html/body/div[2]/div/form/button")
    FacebarkBtn.click()
except NoSuchElementException:
    print("No Need to Login / Unknown NoSuchElementException")

# ==================== DISMISS NOTIFICATIONS ==================== #

driver.switch_to.window(main_window)
time.sleep(2)

try:
    for enable in range(0, 3):
        allowBTN = driver.find_element(By.CLASS_NAME, "btn-primary")
        allowBTN.click()
        time.sleep(0.15)
except NoSuchElementException:
    print("Already Enabled [Location - Notify - Cookies] / Unknown NoSuchElementException")

# ==================== SWIPE RIGHT [MATCH] ==================== #

time.sleep(1)

while True:
    time.sleep(0.1)
    try:
        match_dismiss = driver.find_element(By.CLASS_NAME, "match-popup-link")
        match_dismiss.click()
    except NoSuchElementException:
        try:
            likeBtn = driver.find_element(By.CLASS_NAME, "btn-like")
            likeBtn.click()
        except NoSuchElementException:
            print("No more dogs in your area. Search finished.")
            break

print("Program Finished")