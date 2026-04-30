import time

import pyautogui

from script_helpers import save_screenshot

pyautogui.click(368, 150)
time.sleep(1.2)
pyautogui.hotkey("ctrl", "v")
time.sleep(0.3)
pyautogui.press("enter")
time.sleep(10)

save_screenshot("haimeng_after_scene_upload.png")
