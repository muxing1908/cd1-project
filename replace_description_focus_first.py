import time

import pyautogui

from script_helpers import save_screenshot

pyautogui.doubleClick(335, 401, interval=0.15)
time.sleep(0.4)
pyautogui.hotkey("ctrl", "a")
time.sleep(0.2)
pyautogui.hotkey("ctrl", "v")
time.sleep(1.0)

save_screenshot("description_focus_first.png")
