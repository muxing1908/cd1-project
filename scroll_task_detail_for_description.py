import time

import pyautogui

from script_helpers import save_screenshot

pyautogui.moveTo(1338, 190)
time.sleep(0.3)
pyautogui.scroll(-1200)
time.sleep(1.0)
save_screenshot("task_detail_scrolled.png")
