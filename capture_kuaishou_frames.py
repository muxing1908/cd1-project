import time
import pyautogui

for i in range(1, 5):
    img = pyautogui.screenshot()
    img.save(fr"D:\cd 1\kuaishou_frame_{i}.png")
    time.sleep(1.5)

print("saved")
