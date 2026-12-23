import pyautogui, mss, time

monitor = {"top": 500, "left": 370, "width": 20, "height": 1}
pyautogui.PAUSE = 0

with mss.MSS() as sct:
    while True:
        img = sct.grab(monitor)

        if any(80 < r < 150 for r in img.raw[2::4]):
            pyautogui.keyDown("space")
            time.sleep(0.065)
            pyautogui.keyUp("space")