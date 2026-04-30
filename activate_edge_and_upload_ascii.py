import time

import pyautogui

from project_config import PREPARED_PRODUCT_IMAGE_PATH
from script_helpers import find_haimeng_window, save_screenshot

product_path = str(PREPARED_PRODUCT_IMAGE_PATH)
target = find_haimeng_window()

if target:
    target.activate()
    time.sleep(1)

pyautogui.click(370, 335)
time.sleep(1.2)
pyautogui.write(product_path, interval=0.02)
time.sleep(0.3)
pyautogui.press("enter")
time.sleep(10)

save_screenshot("upload_ascii_result.png")
