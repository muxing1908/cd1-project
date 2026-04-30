import pyautogui
import time

# Click the product image upload area in Haimeng.
pyautogui.click(368, 150)
time.sleep(1.2)

# Paste the ascii path in the file dialog and confirm.
pyautogui.hotkey("ctrl", "v")
time.sleep(0.3)
pyautogui.press("enter")
time.sleep(10)

img = pyautogui.screenshot()
img.save(r"D:\cd 1\haimeng_after_scene_upload.png")
print("saved")
