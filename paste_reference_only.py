import pyautogui
import time

# Paste the prepared Kuaishou link into the lower reference-video field.
pyautogui.click(333, 455)
time.sleep(0.5)
pyautogui.hotkey("ctrl", "a")
time.sleep(0.2)
pyautogui.hotkey("ctrl", "v")
time.sleep(1.0)

img = pyautogui.screenshot()
img.save(r"D:\cd 1\reference_only_done.png")
print("saved")
