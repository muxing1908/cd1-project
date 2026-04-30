import pyautogui
import time

# Click the lower "参考视频" field, not the upper product link field.
pyautogui.click(335, 456)
time.sleep(0.5)
pyautogui.hotkey("ctrl", "a")
time.sleep(0.2)
pyautogui.hotkey("ctrl", "v")
time.sleep(1.0)

img = pyautogui.screenshot()
img.save(r"D:\cd 1\reference_video_correct_field.png")
print("saved")
