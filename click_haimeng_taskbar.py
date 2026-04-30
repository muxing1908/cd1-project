import pyautogui
import time

# Click the Haimeng window icon on the taskbar.
pyautogui.click(1085, 754)
time.sleep(2)
img = pyautogui.screenshot()
img.save(r"D:\cd 1\after_haimeng_click.png")
print("saved")
