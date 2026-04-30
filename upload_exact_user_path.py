import pyautogui
import time

# Use the currently open file dialog to upload the exact user-provided path.
pyautogui.click(298, 337)
time.sleep(0.3)
pyautogui.hotkey("ctrl", "a")
time.sleep(0.2)
pyautogui.hotkey("ctrl", "v")
time.sleep(0.3)
pyautogui.press("enter")
time.sleep(10)

img = pyautogui.screenshot()
img.save(r"D:\cd 1\upload_exact_user_path_result.png")
print("saved")
