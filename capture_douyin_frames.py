import time
import pyautogui

for i in range(1, 6):
    img = pyautogui.screenshot()
    img.save(fr"D:\cd 1\douyin_frame_{i}.png")
    time.sleep(1.4)

print("saved")
