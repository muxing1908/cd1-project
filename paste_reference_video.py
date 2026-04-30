import pyautogui
import time

# Focus the reference video input in Haimeng and paste the prepared Kuaishou URL.
pyautogui.click(330, 269)
time.sleep(0.4)
pyautogui.hotkey("ctrl", "a")
time.sleep(0.2)
pyautogui.hotkey("ctrl", "v")
time.sleep(1.0)

img = pyautogui.screenshot()
img.save(r"D:\cd 1\reference_video_pasted.png")
print("saved")
