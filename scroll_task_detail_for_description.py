import pyautogui
import time

# Scroll down in the right-side task detail area to reveal more prompt / editable fields if present.
pyautogui.moveTo(1338, 190)
time.sleep(0.3)
pyautogui.scroll(-1200)
time.sleep(1.0)
img = pyautogui.screenshot()
img.save(r"D:\cd 1\task_detail_scrolled.png")
print("saved")
