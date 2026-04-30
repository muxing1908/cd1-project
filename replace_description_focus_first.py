import pyautogui
import time

# Focus the textarea more reliably, select its text, paste prepared script.
pyautogui.doubleClick(335, 401, interval=0.15)
time.sleep(0.4)
pyautogui.hotkey("ctrl", "a")
time.sleep(0.2)
pyautogui.hotkey("ctrl", "v")
time.sleep(1.0)

img = pyautogui.screenshot()
img.save(r"D:\cd 1\description_focus_first.png")
print("saved")
