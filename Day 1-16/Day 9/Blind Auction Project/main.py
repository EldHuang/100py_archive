# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary

import art

bidding = True
highest_bid = 0
highest_bidder = ""
bids = {

}

print(art.logo)

while bidding:
    name = str(input("What is your name >>> "))
    bid = float(input("What is your bid >>> "))

    bids[name] = bid

    still_bidding = input("Another Bid? y/n >>> ")

    if still_bidding.lower() == "y":
        bidding = True
    elif still_bidding.lower() == "n":
        bidding = False
    else:
        print("Wrong Value")

    print("\n" * 100)

for money in bids:
    if bids[money] > highest_bid:
        highest_bid = bids[money]
        highest_bidder = money

print(f"The highest bidder was {highest_bidder} for {highest_bid}!!!")