from bot import InternetSpeedTwitterBot

PROMISED_DOWN = 100
PROMISED_UP = 25

bot = InternetSpeedTwitterBot()

down, up = bot.get_internet_speed()

if down < PROMISED_DOWN or up < PROMISED_UP:
    bot.tweet_at_provider(PROMISED_UP, PROMISED_DOWN)
else:
    print(f"Your internet looks good! \nYour upload is > {PROMISED_UP}, and your download is > {PROMISED_DOWN}")
    print(f"Download Speed: {down}Mbps\nUpload Speed: {up}Mbps")