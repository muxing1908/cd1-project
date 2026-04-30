import pyautogui
import time

# Close the open file dialog first.
pyautogui.press("esc")
time.sleep(1.0)

# Click the lower reference-video field and paste the Kuaishou link.
pyautogui.click(333, 455)
time.sleep(0.5)
pyautogui.hotkey("ctrl", "a")
time.sleep(0.2)
pyautogui.hotkey("ctrl", "v")
time.sleep(1.0)

img = pyautogui.screenshot()
img.save(r"D:\cd 1\reference_video_final.png")
print("saved")
