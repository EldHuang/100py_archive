import os, time
from dotenv import load_dotenv
from datetime import date, timedelta
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By

load_dotenv()

name = os.getenv("name")
email = os.getenv("email")
password = os.getenv("password")

today = date.today()
tuesday = today + timedelta(days=(1 - today.weekday()) % 7)
thursday = today + timedelta(days=(3 - today.weekday()) % 7)

AlreadyBooked = None
AlreadyWaitlisted = None
classesBooked = None
classesWaitlisted = None
attempts = 0
book_attempts = 0
bookedClasses = []

# ==================== SET UP CHROME USER ==================== #

chromeOptions = webdriver.ChromeOptions()
chromeOptions.add_experimental_option("detach", True)
user_data_dir = os.path.join(os.getcwd(), "chrome_profile")
chromeOptions.add_argument(f"--user-data-dir={user_data_dir}")
driver = webdriver.Chrome(options=chromeOptions)

driver.get(url="https://appbrewery.github.io/gym/")
time.sleep(0.25)

# ==================== LOGIN ==================== #
def login():
    global attempts
    attempts += 1

    emailField = driver.find_element(By.NAME, "email")
    emailField.send_keys(Keys.COMMAND + "a")
    emailField.send_keys(Keys.DELETE)
    emailField.send_keys(email)

    passwordField = driver.find_element(By.ID, "password-input")
    passwordField.send_keys(Keys.COMMAND + "a")
    passwordField.send_keys(Keys.DELETE)
    passwordField.send_keys(password)

    submitButton = driver.find_element(By.ID, value="submit-button")
    submitButton.click()

    time.sleep(2)
    try:
        error_message = driver.find_element(By.ID, "error-message").text
        url: str = driver.current_url
    except NameError, NoSuchElementException:
        error_message = ""
        url = ""
    if len(error_message) > 0 and url == "https://appbrewery.github.io/gym/login/":
        print(f"Log In Failed. Attempt #{attempts} - [Network Error]")
        login()

loginButton = driver.find_element(By.CLASS_NAME, "Home_heroButton__3eeI3")
loginButton.click()
login()

# ==================== ALREADY BOOKED COUNT ==================== #

time.sleep(2)
AlreadyBooked = len(driver.find_elements(By.CLASS_NAME, "ClassCard_booked__cxTZ1"))
AlreadyWaitlisted = len(driver.find_elements(By.CLASS_NAME, "ClassCard_waitlisted__ExoHW"))

# ==================== SELECT CLASS ==================== #

classID = driver.find_elements(By.CSS_SELECTOR, "p[id^=class-time-]")
times = [class_ for class_ in classID if "Time: 6:00 PM" in class_.text]

def book_class():
    global book_attempts
    book_attempts += 1
    for t in times:
        parent = t.find_element(By.XPATH, "./ancestor::div[4]").text
        child = t.find_element(By.XPATH, "./ancestor::div[3]")
        if "Tue" in parent or "Thu" in parent:
            class_ = child
            bookButton = driver.find_element(By.ID, f"book-button{class_.get_attribute("id").partition('card')[2]}")
            bookButtonClass = bookButton.get_attribute("class").split()
            bookButton.click()
            time.sleep(2)
            try:
                if "Tue" in parent:
                    network_error = driver.find_element(By.ID, f"class-error-{child.text.split()[0].lower()}-{tuesday}-1800").text
                else:
                    network_error = driver.find_element(By.ID,f"class-error-{child.text.split()[0].lower()}-{thursday}-1800").text
            except NoSuchElementException:
                network_error = ""
            if len(network_error) > 0:
                print(f"Unable To Book Class - Attempt {book_attempts}")
                book_class()
            else:
                if "ClassCard_available__qnHvf" in bookButtonClass:
                    bookedClasses.append(f"[New Booking] {child.text.split("\n")[0]} on {parent.split("\n")[0]}, {child.text.split("\n")[1]}")
                elif "ClassCard_waitlist__F_d1f" in bookButtonClass:
                    bookedClasses.append(f"[Waitlisted] {child.text.split("\n")[0]} on {parent.split("\n")[0]}, {child.text.split("\n")[1]}")
                times.remove(t)
book_class()

# ==================== NEW BOOKED CLASSES ==================== #

time.sleep(0.25)

classesBooked = len(driver.find_elements(By.CLASS_NAME, "ClassCard_booked__cxTZ1")) - AlreadyBooked
classesWaitlisted = len(driver.find_elements(By.CLASS_NAME, "ClassCard_waitlisted__ExoHW")) - AlreadyWaitlisted

# ==================== PRINT STATUS ==================== #

bookingsPage = driver.find_element(By.ID, "my-bookings-link")
bookingsPage.click()

print(f"""
==== BOOKING SUMMARY ====
New Classes Booked: {classesBooked}
Waitlists Joined: {classesWaitlisted}
Already Booked/Waitlisted: {AlreadyBooked + AlreadyWaitlisted}
""")
print("==== NEW BOOKINGS ====")
for x in bookedClasses:
    print(x)
