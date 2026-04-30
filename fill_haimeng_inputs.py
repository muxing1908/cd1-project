import time

import pyautogui

from project_config import HAIMENG_URL, PREPARED_PRODUCT_IMAGE_PATH
from script_helpers import save_screenshot

product_path = str(PREPARED_PRODUCT_IMAGE_PATH)

pyautogui.hotkey("ctrl", "l")
time.sleep(0.4)
pyautogui.write(HAIMENG_URL, interval=0.01)
pyautogui.press("enter")
time.sleep(5)

pyautogui.click(336, 267)
time.sleep(0.3)
pyautogui.hotkey("ctrl", "v")
time.sleep(1)

pyautogui.click(368, 150)
time.sleep(2)
pyautogui.write(product_path, interval=0.01)
time.sleep(0.3)
pyautogui.press("enter")
time.sleep(8)

save_screenshot("haimeng_filled.png")
