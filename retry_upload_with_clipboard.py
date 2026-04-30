import pyautogui
import time

# Re-open upload dialog for product image.
pyautogui.click(372, 334)
time.sleep(1.5)
pyautogui.hotkey("ctrl", "v")
time.sleep(0.3)
pyautogui.press("enter")
time.sleep(8)

img = pyautogui.screenshot()
img.save(r"D:\cd 1\after_clipboard_upload.png")
print("saved")
