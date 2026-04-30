import time

import pyautogui

from project_config import PREPARED_PRODUCT_IMAGE_PATH
from script_helpers import read_reference_url, save_screenshot

product_path = str(PREPARED_PRODUCT_IMAGE_PATH)
reference_url = read_reference_url()

pyautogui.click(371, 335)
time.sleep(1.5)
pyautogui.write(product_path, interval=0.01)
time.sleep(0.3)
pyautogui.press("enter")
time.sleep(6)

pyautogui.click(333, 455)
time.sleep(0.3)
pyautogui.hotkey("ctrl", "a")
time.sleep(0.2)
pyautogui.write(reference_url, interval=0.01)
time.sleep(1)

save_screenshot("haimeng_inputs_ready.png")
