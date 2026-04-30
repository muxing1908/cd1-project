import time

import pyautogui

from script_helpers import save_screenshot

pyautogui.click(303, 386)
time.sleep(0.3)
pyautogui.dragTo(435, 460, duration=0.6, button="left")
time.sleep(0.3)
pyautogui.hotkey("ctrl", "v")
time.sleep(1.0)

save_screenshot("description_replaced_by_drag.png")
