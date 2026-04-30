import time

import pyautogui

from script_helpers import save_screenshot

pyautogui.click(1085, 754)
time.sleep(2)
save_screenshot("after_haimeng_click.png")
