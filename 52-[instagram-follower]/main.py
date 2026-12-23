"""
SETUP ACCOUNT - Run program through first time to make sure
your account is linked with the profile.
Make sure your account is following 'famleigh'

Warning - Instagram is always updating their sites. These lines of code work as of Aug 29th, 2026. The website may change and code may not work.

Warning - Account may be detected for botting if program is run too many times. May result in a ban

Warning - After ~300 follow buttons, instagram will stop you from hitting "follow". There is a daily cap on this program for how many people you can follow in a day.

DO NOT TOUCH COMPUTER WHILE PROGRAM IS RUNNING. MAKE SURE
INSTAGRAM WINDOW IS IN FOCUS
"""

from follower import InstaFollower

follow = InstaFollower()

follow.login()
follow.find_followers()
follow.follow()