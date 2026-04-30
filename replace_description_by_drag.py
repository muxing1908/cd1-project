import pyautogui
import time

# Drag-select only the text inside the description textarea, then paste.
pyautogui.click(303, 386)
time.sleep(0.3)
pyautogui.dragTo(435, 460, duration=0.6, button="left")
time.sleep(0.3)
pyautogui.hotkey("ctrl", "v")
time.sleep(1.0)

img = pyautogui.screenshot()
img.save(r"D:\cd 1\description_replaced_by_drag.png")
print("saved")
