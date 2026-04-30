import time

import pyautogui

from script_helpers import save_screenshot

pyautogui.click(333, 455)
time.sleep(0.5)
pyautogui.hotkey("ctrl", "a")
time.sleep(0.2)
pyautogui.hotkey("ctrl", "v")
time.sleep(1.0)

save_screenshot("reference_only_done.png")
