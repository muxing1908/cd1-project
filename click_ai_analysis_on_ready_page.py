import pyautogui
import time

# Click the AI intelligent analysis button now that the reference video is recognized.
pyautogui.click(368, 610)
time.sleep(10)

img = pyautogui.screenshot()
img.save(r"D:\cd 1\ai_analysis_after_ready.png")
print("saved")
