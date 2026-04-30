import time

import pyautogui

from project_config import HAIMENG_URL
from script_helpers import save_screenshot

pyautogui.hotkey("ctrl", "l")
time.sleep(0.5)
pyautogui.write(HAIMENG_URL, interval=0.02)
pyautogui.press("enter")
time.sleep(6)
save_screenshot("haimeng_opened_in_edge.png")
