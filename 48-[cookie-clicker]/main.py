# NEVER FINISHED THE PROJECT. CODE DOES NOT WORK. SOLUTION CODE HERE:
# https://gist.github.com/TheMuellenator/e2ae460fdf6ef0d37eab2514cb051ebb

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time, re

chrome_options = Options()
chrome_options.add_experimental_option(name="detach", value=True)

driver = webdriver.Chrome(chrome_options)
driver.get("https://ozh.github.io/cookieclicker/")

# ======================= FUNCTIONS ======================= #


MULTIPLIERS = {
    "thousand": 1_000,
    "k": 1_000,
    "million": 1_000_000,
    "m": 1_000_000,
    "billion": 1_000_000_000,
    "b": 1_000_000_000,
    "trillion": 1_000_000_000_000,
    "t": 1_000_000_000_000,
    "quadrillion": 1_000_000_000_000_000,
    "quintillion": 1_000_000_000_000_000_000,
    "sextillion": 1_000_000_000_000_000_000_000,
    "septillion": 1_000_000_000_000_000_000_000_000,
}

def parse_number(s):
    s = s.strip().lower().replace(",", "")

    # Plain integer or float
    try:
        return int(float(s))
    except ValueError:
        pass

    match = re.fullmatch(r"([\d.]+)\s*([a-z]+)", s)
    if not match:
        raise ValueError(f"Cannot parse: {s!r}")

    number, suffix = match.groups()

    if suffix not in MULTIPLIERS:
        raise ValueError(f"Unknown suffix: {suffix}")

    return int(float(number) * MULTIPLIERS[suffix])

def check_cookies_owned():
    num_cookies_owned = driver.find_element(By.ID, "cookies")
    # GET ### COOKIES
    num_cookies_owned = num_cookies_owned.text.split("\n")[0]
    # GET ###
    num_cookies_owned = int(num_cookies_owned.split()[0])
    return num_cookies_owned

def check_upgrades_empty():
    upgrades_section = driver.find_element(By.ID, "upgrades")
    if len(str(upgrades_section.get_attribute("innerHTML"))) > 1:
        return True
    else:
        return False

def check_upgrades():
    cookies_owned = check_cookies_owned()
    p1Owned = driver.find_element(By.ID, "productOwned0").text

    if check_upgrades_empty():
        if int(p1Owned) >= 1:
            u0 = driver.find_element(By.ID, 'upgrade0')
            u1 = driver.find_element(By.ID, 'upgrade1')
            p2Owned = driver.find_element(By.ID, "productOwned1").text
            if p2Owned != "":
                if int(p2Owned) >= 1:
                    u2 = driver.find_element(By.ID, 'upgrade2')
                    p3Owned = driver.find_element(By.ID, "productOwned2").text
                    if p3Owned != "":
                        if int(p3Owned) >= 1:
                            u3 = driver.find_element(By.ID, 'upgrade3')
                            u4 = driver.find_element(By.ID, 'upgrade4')

        upgrades = driver.execute_script("""
        return Game.UpgradesInStore.map(u => ({
            name: u.name,
            price: u.getPrice(),
            id: u.id
        }));
        """)

        if cookies_owned > upgrades[-1]["price"]:
            u4.click()
        elif cookies_owned > upgrades[-2]["price"]:
            u3.click()
        elif cookies_owned > upgrades[-3]["price"]:
            u2.click()
        elif cookies_owned > upgrades[-4]["price"]:
            u1.click()
        elif cookies_owned > upgrades[-5]["price"]:
            u0.click()

def check_shop():
    product_prices = []

    pp0 = parse_number(driver.find_element(By.ID, 'productPrice0').text)
    pp1 = parse_number(driver.find_element(By.ID, 'productPrice1').text)
    pp2 = parse_number(driver.find_element(By.ID, 'productPrice2').text)
    pp3 = parse_number(driver.find_element(By.ID, 'productPrice3').text)
    pp4 = parse_number(driver.find_element(By.ID, 'productPrice4').text)
    pp5 = parse_number(driver.find_element(By.ID, 'productPrice5').text)
    pp6 = parse_number(driver.find_element(By.ID, 'productPrice6').text)
    pp7 = parse_number(driver.find_element(By.ID, 'productPrice7').text)
    pp8 = parse_number(driver.find_element(By.ID, 'productPrice8').text)
    pp9 = parse_number(driver.find_element(By.ID, 'productPrice9').text)
    pp10 = parse_number(driver.find_element(By.ID, 'productPrice10').text)
    pp11 = parse_number(driver.find_element(By.ID, 'productPrice11').text)
    pp12 = parse_number(driver.find_element(By.ID, 'productPrice12').text)
    pp13 = parse_number(driver.find_element(By.ID, 'productPrice13').text)
    pp14 = parse_number(driver.find_element(By.ID, 'productPrice14').text)
    pp15 = parse_number(driver.find_element(By.ID, 'productPrice15').text)
    pp16 = parse_number(driver.find_element(By.ID, 'productPrice16').text)
    pp17 = parse_number(driver.find_element(By.ID, 'productPrice17').text)
    pp18 = parse_number(driver.find_element(By.ID, 'productPrice18').text)
    pp19 = parse_number(driver.find_element(By.ID, 'productPrice19').text)

    product_prices.append(pp0)
    product_prices.append(pp1)
    product_prices.append(pp2)
    product_prices.append(pp3)
    product_prices.append(pp4)
    product_prices.append(pp5)
    product_prices.append(pp6)
    product_prices.append(pp7)
    product_prices.append(pp8)
    product_prices.append(pp9)
    product_prices.append(pp10)
    product_prices.append(pp11)
    product_prices.append(pp12)
    product_prices.append(pp13)
    product_prices.append(pp14)
    product_prices.append(pp15)
    product_prices.append(pp16)
    product_prices.append(pp17)
    product_prices.append(pp18)
    product_prices.append(pp19)

    cookies_owned = check_cookies_owned()

    for i in range(0, 20):
        if cookies_owned > product_prices[i]:
            globals()[f"p{i}"].click()

# ======================= LANGUAGE SETUP ======================= #

time.sleep(2)
language = driver.find_element(By.ID, "langSelect-EN")
language.click()

# ======================= SET VARIABLES ======================= #

time.sleep(0.1)

cookie = driver.find_element(By.ID, "bigCookie")

p1 = driver.find_element(By.ID, 'product1')
p2 = driver.find_element(By.ID, 'product2')
p3 = driver.find_element(By.ID, 'product3')
p4 = driver.find_element(By.ID, 'product4')
p5 = driver.find_element(By.ID, 'product5')
p6 = driver.find_element(By.ID, 'product6')
p7 = driver.find_element(By.ID, 'product7')
p8 = driver.find_element(By.ID, 'product8')
p9 = driver.find_element(By.ID, 'product9')
p10 = driver.find_element(By.ID, 'product10')
p11 = driver.find_element(By.ID, 'product11')
p12 = driver.find_element(By.ID, 'product12')
p13 = driver.find_element(By.ID, 'product13')
p14 = driver.find_element(By.ID, 'product14')
p15 = driver.find_element(By.ID, 'product15')
p16 = driver.find_element(By.ID, 'product16')
p17 = driver.find_element(By.ID, 'product17')
p18 = driver.find_element(By.ID, 'product18')
p19 = driver.find_element(By.ID, 'product19')

while True:
    cookie.click()
    check_shop()

