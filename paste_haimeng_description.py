import pyautogui
import time

# Focus the description textarea and replace it with the prepared script.
pyautogui.click(358, 424)
time.sleep(0.5)
pyautogui.hotkey("ctrl", "a")
time.sleep(0.2)
pyautogui.hotkey("ctrl", "v")
time.sleep(1.0)

img = pyautogui.screenshot()
img.save(r"D:\cd 1\haimeng_description_pasted.png")
print("saved")
