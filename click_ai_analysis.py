import pyautogui
import time

# Click the AI analysis bar under the reference video field.
pyautogui.click(370, 505)
time.sleep(8)

img = pyautogui.screenshot()
img.save(r"D:\cd 1\after_ai_analysis_click.png")
print("saved")
